# D5 Social — Reddit, X/Twitter, Lobsters, Bluesky, Mastodon, Lemmy, Discord/Telegram public archives

Lane D5 (Pi Executor, read-only). Working folder /Users/shafqat/projects/harness-benchmarks; scratches in work/D5/.
Known list read at start: ../omp-benchmarks/report-final.md §§2, 6, 7 in full (13 tests with OMP; Pi-no-OMP tests incl. Artificial Analysis coding-agents index, Vals harness benchmark, Arena HarnessTax, Composio tests; §7: "Reddit, Lobsters, X — Blocked by login or bot-check walls"). Items below are marked **new** / **update to known** / **known** against that list.
Captures: captures/ held q01–q57 + adv/and files by the end of this run (INDEX.txt lists them; walls: "SKIP reddit.com … the built-in browser refuses the site under access policy", "SKIP lobste.rs/search: bot-check page ("Making sure you're not a bot!"), not bypassed", "SKIP x.com/search: redirected to the login wall"). Social-post items sourced from captures are cited as **built-in browser capture** with the q-file. All other items were read with curl/gh/python (raw HTML/API/JSON) — recorded per entry.

## Method summary (full log at end)

What works without login: **Lemmy `/api/v3/search` + `/api/v3/post?id=`** (lemmy.world) — including the `!ai_reddit` mirror community (creator handle `eifachposte`, origin lemmy.durstig.online) which reproduces Reddit post bodies with an "[Original Reddit post](https://www.reddit.com/r/...)" link, so Reddit measured posts can be read and traced to their reddit.com URL without Reddit access. **Bluesky `api.bsky.app` searchPosts** works (the `public.api.bsky.app` host 403s). **Lobste.rs** tag JSON works; search HTML works via curl (the built-in browser hit a bot check that curl did not). **PullPush** works only intermittently (author-scoped queries answered; free-text `q=` timed out repeatedly). Reddit direct JSON/RSS 403/login-walled; Arctic Shift HTTP 500; Mastodon status search returns empty on every instance tried; X mirrors dead/suspended; Discord invite pages expose only member counts; Telegram `t.me/s/<channel>` exposes a feed but the probed channel is an aggregator, not a harness community.

---

### Cline recursive self-improvement on Terminal-Bench (X post, via Bluesky quotes)

- URL (primary source, as linked): https://x.com/cline/status/2082544250148057240 — plus copies traced back to it: Bluesky quotes by @jorvex609.bsky.social (2026-07-30) and @arafatkatze.bsky.social; a second-hand summary by @keithfawcett.bsky.social on Bluesky (2026-12-18, twice). X itself not read (login wall; mirrors dead — see leads). Numbers below are from the Bluesky quote text, which reproduces the X post verbatim.
- Publisher / who ran it; date: Cline (@cline on X), reported 2026-07-30 (Bluesky quote dates 2026-07-30T05:51:50Z and 2026-07-30T08:37:27Z). "17 hours later" implies a run on ~2026-07-29/30.
- Harnesses compared and models used; same-model comparison? One harness before/after (Cline harness v1 vs Cline harness after Kimi-K3-driven self-improvement). Model: Kimi K3 (as the improver; presumably also the agent model — the quoted text does not separate the two roles). Same-model before/after: yes, by construction ("We had Kimi K3 recursively self-improve the Cline harness"), but no independent control.
- Task set and size; metric: Terminal-Bench (version not stated in the quoted text; the later Bluesky summary says "Terminal-Bench 2.1"). Size not stated. Metric: pass rate (%) and total run cost ($).
- Headline result, raw source line quoted: "We had Kimi K3 recursively self-improve the Cline harness to improve its own performance. 17 hours later, it went from 77.5% to 88.8% on Terminal Bench, and cut run cost from $79 to $49.8." (Bluesky @jorvex609.bsky.social quoting/recalling @cline on X, https://x.com/cline/status/2082544250148057240). Second-hand Bluesky summary (@keithfawcett.bsky.social, 2026-12-18): "In an internal test on the Terminal-Bench 2.1 coding benchmark, Cline's agent harness took an open-weight model's score from 77.5% to 88.8%. Same model. Better harness."
- Status: **new**; how read: Bluesky API (api.bsky.app searchPosts) quoting the X post; X post itself not opened (mirrors offline/suspended, see leads). Confidence: **medium** (numbers quoted verbatim by two Bluesky accounts incl. the X external-embed description, but primary X page unread; Terminal-Bench version only from the later summary; task count unstated).

### Kimchi harness comparison — GLM-5.2 across four harnesses on Terminal-Bench 2.1 (blog found via social)

- URL (primary source): https://kimchi.dev/blog/same-model-different-harness-terminal-bench (title "Same Model, Different Results: What Actually Separates AI Coding Agents"); found via built-in browser capture q04 (Google result #3: "Same model, same 89 tasks, same benchmark. The harness made a 13-point difference."). No social post with numbers was located for it (Bluesky/Lemmy searches for it returned 0).
- Publisher / who ran it; date: Kimchi (kimchi.dev). Page read 2026-12-23 via curl; the page itself gives no publication date in the extracted text (an August run is referenced in the follow-up post below: "We ran a similar comparison in August").
- Harnesses compared and models used; same-model comparison? **Yes — strict same-model.** Harnesses: Kimchi, Claude Code, OpenCode (spelled "Opencode" on the page), Cursor. Model: GLM-5.2 in every row, single-model, no routing, inference via Moonshot's API.
- Task set and size; metric: Terminal-Bench 2.1, 89 tasks × 5 runs, averaged pass rate.
- Headline result, raw source lines quoted: "We ran GLM-5.2 through four AI coding harnesses on Terminal-Bench 2.1. Same model, same 89 tasks, same benchmark. The harness made a 13-point difference."; "Against Claude Code and Opencode, the difference is large: 7.2 and 12.8 points respectively. Against Cursor, it's narrower - 3.6 points."; "The same model can score 72.6% or 59.8% depending on what sits between it and the terminal."; caveat quoted: "The Opencode numbers are real results, but from different time periods. The version and inference stability differ from the other harnesses. Take that 59.8% as directional, not as a controlled comparison." Per-harness percentages other than Kimchi 72.6% and OpenCode 59.8% are shown only in a chart image and were not in the page text, so they are not recorded here.
- Status: **new**; how read: curl raw HTML (kimchi.dev) + built-in browser capture q04 as the discovery lead. Confidence: **high** for 72.6%/59.8%/13-point spread and the stated caveats; per-harness Claude Code/Cursor percentages **low** (chart-only, not quoted).

### Kimchi vs DeepSeek Harness (dsh) — GLM-5.3-Flash on Terminal-Bench (blog found via social-adjacent search)

- URL (primary source): https://kimchi.dev/blog/deepseek-harness-vs-kimchi-terminal-bench ("We ran DeepSeek Harness against Kimchi on the same model. It lost by 22 points").
- Publisher / who ran it; date: Kimchi. Page: "DeepSeek Harness (dsh) came out on August 13, 2026… Terminal-Bench, official methodology, five trials per dsh preset … in October 2026."
- Harnesses compared and models used; same-model comparison? **Yes.** Kimchi vs DeepSeek Harness presets minimal / standard / creator. Model: GLM-5.3-Flash on both sides, maximum reasoning. (Kimchi states it deliberately did not use a DeepSeek model.)
- Task set and size; metric: Terminal-Bench (version unstated on the page extract), 5 trials per preset, average pass rate; cost in dollars.
- Headline result, raw source lines quoted: "Same model, same benchmark, same conditions. Kimchi passed 69.4% of Terminal-Bench tasks. DeepSeek Harness's best preset passed 47.1%."; "Kimchi passed 69.4% of tasks at $36.03. The best dsh preset passed 47.1%. That's a 22.3-point gap on the same model."; "Same model, same benchmark, three presets: 44.0% to 47.1%."; minimal preset: "It scored 46.9% - three points higher than standard, the full agent with every tool enabled."
- Status: **new**; how read: curl raw HTML. Confidence: **high** (all numbers in page text; vendor-run caveat: Kimchi sells the winning harness).

### Freehand harness paper (Microsoft) — bash-only harness vs first-party CLIs, Pi and OpenCode included

- URL (primary source): https://arxiv.org/abs/2612.02442 ("Freehand: The Bitter Lesson Comes to Agent Harnesses", submitted 1 Dec 2026, rev. 9 Dec 2026); code https://github.com/microsoft/FreeHand. Social copies traced back to it: Bluesky @pyvren.bsky.social (2026-12-03: "Freehand beats Codex, Claude Code, and Gemini CLI by 5.1 points average at 49% lower cost across 11 frontier-model settings, but first-party harnesses still win with weaker models"); @techwhoknows.com (2026-12-07: "Microsoft says its new open-source agent harness, Freehand, beats Codex and Claude Code on score and cost in all 11 of its own benchmark settings… With weaker models the order flips."); The New Stack write-up https://thenewstack.io/bash-only-agent-harness/ (found via Bluesky @swiftrecap.bsky.social). **Conflict recorded:** social summaries say "49% lower cost"; the paper's own abstract/text says "45% lower cost" (see quoted lines). Both are recorded; the paper figure is treated as primary.
- Publisher / who ran it; date: Microsoft (Freehand authors; first author Zezi Zeng et al.). arXiv 2026-12-01 / v2 2026-12-09. One-tool-agent replication below is independent (Family Digital Foundation, runs 8–9 Dec 2026).
- Harnesses compared and models used; same-model comparison? **Yes (within each setting).** Freehand vs each model's first-party CLI (Codex, Claude Code, Gemini CLI), and also OpenCode, Pi, DeepSeek Harness, mini-swe-agent, plus a bash-only ablation harness. Models (3 frontier families, high reasoning): GPT-6-astra, Claude Opus 5.5, Gemini 4 Carbon ("GPT-4o-astra" in one secondary summary is recorded as a secondary-source error; the paper's Table 2 says GPT-6-astra).
- Task set and size; metric: five benchmarks — Terminal-Bench 4 (63 tasks, 5 rounds), Terminal-Bench Science (70 tasks, 3 rounds), Agents' Last Exam (105 tasks, 3 rounds), OSWorld 2.1 (108 tasks, 3 rounds), AutomationBench (600 tasks, 2 rounds); 11 settings = model×benchmark cells. Metric: mean official score (%), per-task cost ($), normalized runtime (min).
- Headline result, raw source lines quoted (paper abstract): "It outscores the first-party harness of every model (Codex, Claude Code, and Gemini CLI) in all 11 settings, by 5.1 points on average at 45% lower cost, and runs fastest on average: in a controlled side-by-side rerun, each of the other harnesses takes 17–62% longer." Table 2 spot lines (score % / cost $): Terminal-Bench 4, GPT-6-astra: Codex 54.6/6.13, OpenCode 54.3/5.33, mini-swe-agent 53.7/4.33, Pi 51.1/4.06, DeepSeek Harness 51.1/16.91, **Freehand 57.1/3.34**; Claude Opus 5.5: Claude Code 54.9/4.91, Pi 57.1/5.23, DeepSeek Harness 57.5/4.10, **Freehand 61.9/3.38**; Agents' Last Exam, GPT-6-astra: Codex 63.6/4.64, Pi 66.5/2.76, **Freehand 67.5/2.06**; OSWorld 2.1, Claude Opus 5.5: Claude Code 74.9/4.47, Pi 72.9/2.77, DeepSeek Harness 77.7/7.42, **Freehand 80.1/2.09**. New Stack's Philipp Schmid bash-only experiment (same model Gemini 4 Argon, ~350 tasks, scores 69.4%–74.9%, harness caveat "he ran each task only once per harness") is a related but separate measurement reported in the same article.
- Status: **new** (not in the known list; broader than any known Pi test — includes Pi, OpenCode, mini-swe-agent, DeepSeek Harness rows). How read: curl arXiv abs + HTML full text (Table 2 extracted), GitHub repo search via gh, Bluesky searchPosts for the social copies, curl thenewstack.io. Confidence: **high** for the paper's Table 2 numbers; **medium** for the "49% lower cost" social figure (conflicts with the paper's 45% — recorded as a conflict, paper preferred).

### One-tool-agent: independent Freehand replication vs Claude Code (600 runs)

- URL (primary source): https://github.com/family-digital/one-tool-agent (README + RESULTS.md + runs.csv, 600 recorded runs).
- Publisher / who ran it; date: Family Digital Foundation. Runs 8–9 December 2026, package 10 December 2026 (README). Found via gh repo search during the Freehand trace.
- Harnesses compared and models used; same-model comparison? **Yes within each arm.** One-tool Python-interpreter loop in 8 arms (minimal, framed, prescriptive, freehand, freehand-no-meter, no-prompt, be-curious, claude-code) vs Claude Code headless (`claude -p`). Models: Claude Opus 5.5 and Claude Sonnet 5.5.
- Task set and size; metric: 36 own tasks (24 short + 12 long), 600 runs total. Metric: solved count, $/run, minutes, model calls, input tokens/call; paired cost/time ratios with 95% CIs.
- Headline result, raw source lines quoted: "**Claude Code cost about twice as much for the same answers on short tasks.** That is 1.94× on Opus and 2.05× on Sonnet, and 1.41× and 1.31× on long tasks. Both solved essentially every task."; "Claude Code sent about 28,000 input tokens a call, the one-tool loop about 6,000, over about the same number of calls." RESULTS.md table line (short tasks, Opus): minimal 24/24 solved, $0.13/run, 45,446 input tokens; claude-code 24/24, $0.25/run, 210,099 input tokens. Also: "No model ever edited its own context… 0 edits in 96 runs."
- Status: **new**; how read: gh (repo view + README/RESULTS.md via API). Confidence: **high** (runs published as CSV; statistics in RESULTS.md).

### Benzi compiler-backed harness — SWE-bench Verified + 24-bug cross-harness efficiency (Reddit, via Lemmy mirror + PullPush + primary site)

- URL (primary source): https://varianttech.net/benchmark and https://github.com/oooscoos/Benzi. Reddit posts traced to it: r/ArtificialInteligence/comments/1wx4i7i (2026-10-04, u/DonkeyTheKing), r/ArtificialInteligence/comments/1wvc18a (2026-10-01), r/ClaudeCode/comments/1wi39dz, r/ArtificialInteligence/comments/1wd59hx, r/ArtificialInteligence/comments/1x67j9g ("Newly released compiler-backed agent scores 82.4% @ <3¢ a fix"). Lemmy mirror copies: lemmy.world posts 52696789, 52608683, 53149680 (community !ai_reddit). PullPush author search for DonkeyTheKing returned the same posts with permalinks.
- Publisher / who ran it; date: Benzi author (u/DonkeyTheKing; varianttech.net). Reddit posts Sep–Oct 2026; benchmark page read 2026-12-23.
- Harnesses compared and models used; same-model comparison? Cross-harness part: Benzi (Sonnet and DeepSeek variants) vs Claude Code (Sonnet), DeepSeek Harness, OpenCode — mixed same/different models (Sonnet-to-Sonnet lines read are same-model; DeepSeek columns are cheaper-model columns, flagged on the page). SWE-bench part: Benzi alone on DeepSeek V4.1-Flash.
- Task set and size; metric: (a) SWE-bench Verified, 500 issues; (b) 24 GitHub bug-fix issues across 10 languages, one run per harness per bug. Metrics: resolved %, $/task; source lines read, wall time, $/fix.
- Headline result, raw source lines quoted — **conflict/update recorded**: Reddit (2026-10-04): "Scores 78.2% (391/500) on SWE-bench Verified using DeepSeek V4 flash @ < 10 cents a fix." and "Benzi Sonnet reads far less source code (9,125 lines) than Claude Code Sonnet (20,704), DeepSeek's harness (43,598), and OpenCode (65K+ LOC -- disqualified due to repeated failure)". Current primary page/GitHub (read 2026-12-23): "Benzi harness on SWE-bench Verified. 82.6% of 500 real issues resolved at 1.85¢ a task." / GitHub: "413 of 500 resolved (82.6%) for $9.26 in total, 1.85¢ per task, with 97.6% of input tokens served from cache." and "The full SWE-bench Verified set — 500 real GitHub issues from twelve Python repositories — run end to end on DeepSeek V4.1-Flash". The Reddit-era 78.2%/391 figure and the current 82.6%/413 figure are **both** recorded; the later one supersedes it on the primary page. A third intermediate Reddit figure (82.4%, 2026-10-15 post) also appears in the Lemmy mirror.
- Status: **new** (update noted inside); how read: Lemmy API mirror (full bodies) + PullPush author search + curl varianttech.net/benchmark + curl GitHub repo page. Confidence: **high** for the current primary-page figures and for the Reddit figures as-posted; **medium** on whether the 24-bug lines-read chart's per-bug values (chart-only) — mechanism quoted, per-bug numbers not extracted.

### Entelligence GLM-5.2 vs Claude Opus inside Claude Code (Reddit → primary blog)

- URL (primary source): https://entelligence.ai/blogs/glm-5-2-vs-claude-opus-coding-benchmark. Reddit posts: r/ArtificialInteligence/comments/1uem8m2 and r/ClaudeCode/comments/1uf02u2 (both 2026-06-25, u/entelligenceai17), via Lemmy mirror posts 48608430 / 48611118.
- Publisher / who ran it; date: Entelligence (entelligence.ai; Reddit handle u/entelligenceai17). Blog read 2026-12-23 via curl.
- Harnesses compared and models used; same-model comparison? **No — same harness, different models (the inverse design, included because it isolates the model inside one harness).** One harness (Claude Code) on terminal-bench tasks; models GLM-5.2 vs Claude Opus.
- Task set and size; metric: 45 terminal-bench tasks, 40-turn budget, binary pass/fail by hidden tests, 1 run each (plus a double-budget rerun of the hardest tasks). Turns/tokens/cost recorded.
- Headline result, raw source lines quoted: "each solved exactly 25 of 45."; "they agreed on 43 of 45 (24 both solved, 19 both failed)"; "with prompt caching on, GLM landed at ~46% of Opus's spend (~$15 vs $32.67) for the identical result. Even uncached it was already ~10% cheaper."; "it runs ~37% more turns (760 vs 554) to reach the same answers". Blog header line: "GLM-5.2 matched Claude Opus on 45 real coding-agent tasks same results, same failures at ~46% of the cost with prompt caching on."
- Status: **new**; how read: Lemmy API full post bodies + curl primary blog. Confidence: **high**.

### AutoDev Studio SDLC pipeline vs cold Claude Code (Reddit, via Lemmy mirror)

- URL (primary source): the Reddit post itself (no separate benchmark page linked in the mirrored body; body truncated in mirror at ~5,600 chars — see leads). Post: https://www.reddit.com/r/ArtificialInteligence/comments/1v7zx8a/opensource_sdlc_harness_that_beat_claude_code_on/ (2026-07-27), via Lemmy post 49965624 (!ai_reddit).
- Publisher / who ran it; date: AutoDev Studio author (Reddit, 2026-07-27). Author handle not preserved in the mirror body extract.
- Harnesses compared and models used; same-model comparison? AutoDev Studio multi-stage pipeline (per-stage model choice; coding stages natively on Claude Code, Codex, Cursor, Aider, or Gemini CLI) vs a cold single-agent Claude Code run. Models not fixed per stage in the post — **no**. 
- Task set and size; metric: two large Python repos (35k and 82k lines); tasks where the pipeline localized well: 6 tasks. Metric: $ cost and turns per fix.
- Headline result, raw source lines quoted: "A cold Claude Code run spent 6.83 dollars and 207 turns hunting one bug in an 82,000 line repo. My pipeline localized and fixed the same bug for about 1.70 dollars."; "In my benchmarks on two large Python repos (35k and 82k lines), the tuned pipeline beat a cold single-agent run on 6 of 6 well-localized tasks, between 7 and 75 percent cheaper."
- Status: **new**; how read: Lemmy API post body (mirror). Confidence: **medium** (primary benchmark page/full body not retrieved; numbers are the author's self-report).

### Agent Arena (local): AutoGen / CrewAI / LangGraph / MetaGPT vs author's GenOS (Reddit, via Lemmy mirror)

- URL (primary source): the Reddit post itself. Post: https://www.reddit.com/r/ArtificialInteligence/comments/1vya9if/i_benchmarked_autogen_crewai_langgraph_and/ (2026-08-25), via Lemmy post 51112125. "Raw Data" section truncated in the mirror.
- Publisher / who ran it; date: Reddit author (2026-08-25); framework under test includes the author's own "GenOS / Agent OS".
- Harnesses compared and models used; same-model comparison? **Yes.** AutoGen (GroupChat), CrewAI (hierarchical), MetaGPT (SOP cascade), LangGraph (FSM), GenOS (author's). One local model for all: qwen2.5-coder:14b on an RTX A4500.
- Task set and size; metric: 1 task (Rust auth + rate-limiting middleware: sha2 + subtle::constant_time, <1ms under 10k load, 100% coverage, 0 clippy warnings), 1 run per framework. Metric: constraint satisfaction, tokens, compile/test outcomes.
- Headline result, raw source lines quoted: "Exact same local model for everyone (qwen2.5-coder:14b), isolated environments (sandboxes), same scaffolding."; AutoGen: "burning through 517,000 tokens"; GenOS: "It was the only one to deliver the 3 security constraints (SHA-256, validation, constant-time subtle) with a modular 117-line architecture. Out of 5 unit tests, 3 passed."; LangGraph "failed to compile the Rust code within the 6-iteration limit".
- Status: **new** (very small — 1 task; marked as such); how read: Lemmy API full body. Confidence: **medium** (raw-data section truncated in mirror).

### Stet 56-task real-repo comparison: GPT-5.5 / GPT-5.4 vs Opus 4.7 in native harnesses (Reddit, via Lemmy mirror)

- URL (primary source): the Reddit post itself. Post: https://www.reddit.com/r/ClaudeCode/comments/1t0xrad/gpt55_vs_gpt54_vs_opus_47_on_56_real_coding_tasks/ (2026-05-01), via Lemmy post 46305914. Author's framework: Stet.
- Publisher / who ran it; date: Reddit author (builds Stet), 2026-05-01.
- Harnesses compared and models used; same-model comparison? **No — native-harness pairing.** Each model in its native harness: OpenAI models in Codex CLI, Anthropic models in Claude Code, default settings. Models: GPT-5.5, GPT-5.4, Opus 4.7.
- Task set and size; metric: 56 real coding tasks (27 from Zod, 29 from graphql-go-tools). Metric: tests passed, behavioral equivalence to the human patch, code-review acceptability, footprint risk, craft/discipline rubrics, tokens, wall-clock.
- Headline result, raw source lines quoted: "Each model ran in its native agent harness at default settings: Anthropic models in Claude Code, OpenAI models in OpenAI Codex CLI."; "GPT-5.5 is the quality leader. It passes the most tests, matches the human patch most often, and clears the reviewer about three times as often as Opus."; "On Zod, GPT-5.5 and Opus tie on tests. GPT-5.5 wins on reviewer judgment. Opus wins on diff size." Full scorecard tables were beyond the mirror extract retrieved; no per-model counts are recorded here beyond these quoted lines.
- Status: **new**; how read: Lemmy API full post body. Confidence: **medium** (headline claims quoted; numeric scorecard not extracted).

### checkmate plugin benchmark — Claude Code with/without a goal-driven skill (Reddit, via Lemmy mirror)

- URL (primary source): https://github.com/rover-001/checkmate ("the harness is in /benchmarks"). Reddit post: https://www.reddit.com/r/ClaudeCode/comments/1xe34m5/i_built_checkmate_a_claude_code_plugin_that_makes/ (2026-10-24, u/_rover_dev), via Lemmy post 53533106.
- Publisher / who ran it; date: checkmate author, 2026-10-24.
- Harnesses compared and models used; same-model comparison? **Yes.** Claude Code baseline vs checkmate plugin (and ultra mode), one model: claude-opus-5.5.
- Task set and size; metric: 40 tasks × 3 runs (feature/bugfix/refactor/QA), automated pass/fail. Metrics: pass rate, median output tokens/steps/wall time (medians among passed runs).
- Headline result, raw source lines quoted: "Pass rate • baseline: 86.7% • checkmate: 98.3% • ultra: 95.8%"; "Median output tokens • baseline: 562 • checkmate: 274 • ultra: 203"; "Total tokens only drop about 20% (53.8k → 42.9k)". Caveat quoted: "I ran this on one model (claude-opus-5.5), so treat it as a first result and not a general claim."
- Status: **new**; how read: Lemmy API full body. Confidence: **high** for the quoted medians (primary repo not opened).

### Token optimizers benchmark ("The Token Savings Illusion") — 15 add-ons × 3 agents (Reddit → primary site)

- URL (primary source): https://merlinhu1.github.io/token-optimization-research/ and https://github.com/merlinhu1/token-optimization-research. Reddit post: https://www.reddit.com/r/ClaudeCode/comments/1xajcnt/i_tested_15_token_optimizers_heres_what_actually/ (2026-10-20, u/Middle_Key8737), via Lemmy post 53360780.
- Publisher / who ran it; date: independent researcher (no sponsors), 2026-10-20.
- Harnesses compared and models used; same-model comparison? **Yes within each agent.** 15 token-saving add-ons (MCP indexes, compressors, hooks, skills) each vs the same agent bare. Agents: Claude Code, Codex CLI, OpenCode (page glossary: "Claude Code runs Claude Opus 5; Codex CLI and OpenCode run …"). Models per agent fixed.
- Task set and size; metric: six real upstream bug fixes × 2 repos (JS + Python); 15 tools × 3 agents × 2 repos = 79 combinations tested, promising ones rerun. Metric: cost = fresh input + 0.1×cached + 6×output; noise band from repeated bare runs.
- Headline result, raw source lines quoted: "Same six bug fixes, same pinned Claude Code build, no tools installed: across 7 identical runs the bill varied by up to 54.5%."; "Across 15 tools × 3 agents × 2 repos, only 9 of 79 combinations beat that noise when tested again."; "With Claude Code, 7 tools held up on a JavaScript repo and zero on a Python repo."
- Status: **new**; how read: Lemmy API body + curl primary site. Confidence: **high** for the headline counts (page's per-tool charts are interactive; counts quoted from post + page text).

### TestDino Harness Overhead Benchmark — first-call token prefix of 11 agents (found via built-in browser capture)

- URL (primary source): https://testdino.com/blog/harness-overhead-benchmark/ (also found via built-in browser capture q01/q02/q04/q12). 
- Publisher / who ran it; date: TestDino. Run 8 October 2026, published 21 Nov 2026 (capture + page).
- Harnesses compared and models used; same-model comparison? 11 agents, each on its own default model (page caveat: 4 tokenizers; "a 5 to 10% gap between neighbours should be read as a tie") — **no** (harness-prefix measurement, each vendor default). Agents named in page text: Claude Code 2.1.293, Codex CLI, Cursor CLI, Copilot CLI, Gemini CLI, Cline, OpenCode, Pi, Qwen Code, Kiro CLI, Aider (Amp dropped for paid credits).
- Task set and size; metric: one clean Playwright repo, trivial prompt ("reply with the single word OK"), headless, first model call's input tokens (uncached + cache writes + cache reads), 3 runs per agent, median reported.
- Headline result, raw source lines quoted: "We measured 11 coding agents in one Playwright repo. The first call alone ranged from 1,894 to 31,798 tokens."; "The spread between the lightest and heaviest harness is 16.8 times"; "Pi sends 1,894 tokens"; "Claude Code's clean-profile figure of 31,480"; "Kiro's own breakdown…: 31,722 of its 31,798 tokens are tool definitions"; "Cursor's CLI came in at 13,174 on the same prompt"; Cline 5,382 (on GPT-6 Astra); Aider "around 2,500 tokens on a model it has an edit-format profile for, and drops to 605 on one it does not." Full ranked table is in the page (chart/table); only text-quoted figures are recorded here.
- Status: **new**; how read: curl raw HTML + built-in browser capture q01/q02/q04/q12 as discovery. Confidence: **high**.

### Surge AI harness-add-on benchmark — vanilla vs Superpowers / Compound Engineering / goal+review (blog found via built-in browser capture)

- URL (primary source): https://surgehq.ai/blog/benchmarking-coding-agent-harnesses (title "We Benchmarked Coding Agent Harnesses. Thinking Harder Beat All of Them."), found via built-in browser capture q01. (The guessed URL returned the article; date line on page: "December 18, 2026 / November 3, 2026".)
- Publisher / who ran it; date: Surge AI (Nick Heiner). November 2026.
- Harnesses compared and models used; same-model comparison? **Yes.** All in Claude Code on Opus 5.5: vanilla Claude Code, Superpowers plugin, Compound Engineering, Claude Code /goal + /code-review, plus vanilla at xhigh effort.
- Task set and size; metric: 100 real software-engineering tasks from Surge's "sudo L7" benchmark (expert rubrics over 8 dimensions). Metric: rubric score (points), cost multiple.
- Headline result, raw source lines quoted: "We benchmarked 4 coding-agent harness setups on 100 real software engineering tasks. Simply letting Claude think harder beat all of them. The most elaborate setup had 37 skills, spawned 17 agents, cost 8× as much, and still performed worse than vanilla Claude Code."; "Running vanilla Claude Code at xhigh effort improved its score by 11.3 points, compared with 2–3 points for the most effective harness additions."; "Superpowers improved performance by 2.4 points while increasing cost by just 10%. Claude Code's /goal and /code-review combination improved performance by 3.3 points at 1.8× cost."; "Xhigh delivered the largest improvement we measured, at 3.5× the cost of medium-effort vanilla."
- Status: **new**; how read: curl raw HTML + built-in browser capture q01 as discovery. Confidence: **high**.

### "Same Model, Different Harness" (Lewis) — context-management treatment inside one harness (arXiv, found via built-in browser capture)

- URL (primary source): https://arxiv.org/abs/2608.26218 (Sydney Lewis, submitted 26 Aug 2026). Found via built-in browser capture q04. A related 8090.ai write-up URL from the capture (https://www.8090.ai/research/same-model-different-harness-coding-agent-results) returned HTTP 404 on curl — recorded under leads.
- Publisher / who ran it; date: Sydney Lewis (8090 Research per capture). 2026-08-26.
- Harnesses compared and models used; same-model comparison? **Yes — two configurations of the same harness** (control: full conversation in time order; treatment: mechanically shortened older tool results + stalled-work response). Models: one primary model for the full comparison plus three additional models with a frozen treatment; "Qwen3.6 comparisons" named for the wide-window arm. (Model names beyond Qwen3.6 not in the abstract extract.)
- Task set and size; metric: three coding benchmarks (SWE-bench Verified, SWE-bench Pro, FeatureBench). Tight-window Verified cohort: 169 tasks, 20,480-token window, 480-second attempt endpoint. Metric: mean per-task fail-to-pass fraction (F2PF), complete solutions.
- Headline result, raw source lines quoted (abstract): "Under tight context, the treatment raises mean per-task fail-to-pass fraction (F2PF) in all three pressure comparisons and increases complete solutions on SWE-bench Verified and SWE-bench Pro."; "on this cohort, treatment raises mean per-task F2PF from 28 percent to 49 percent and complete solutions from 43 to 72."
- Status: **new**; how read: curl arXiv abs page + built-in browser capture q04 as discovery. Confidence: **high** for abstract figures.

### BenchGen re-reads of Artificial Analysis + Harness-Bench indexes (blogs found via built-in browser capture)

- URL (primary sources): (a) https://benchgen.com/blog/coding-agent-harness-benchmark-2026 ("Best Coding Agent Harness 2026: Same Model, 14 Harnesses, Up to 11 Points Apart"); (b) https://benchgen.com/blog/harness-benchmark-leaderboard-2026 ("Harness Benchmark Leaderboard 2026: 7 Harnesses, 10 Models, No Single Winner"). Found via built-in browser capture q04/q01. Both explicitly re-read third-party boards — record as **secondary** (primary boards are other lanes' territory), included because D5 found them via social/search captures and they carry harness-comparison numbers not in the known list in this form.
- (a) Publisher/date: BenchGen, read 7 Dec 2026 of the Artificial Analysis Coding Agent Index v2.1. Same-model? Two models (GLM-5.3-Flash, GPT-6 Luna) each through 13–14 harnesses at max effort, default settings. Task set: index = FrontierCode-AA 2.0 (132 tasks) + Terminal-Bench 4.1 (66 tasks) + SWE-Atlas-QnA-AA (124 tasks), 3 runs each. Headline lines quoted: "the same GLM-5.3-Flash scores 38.9 in Claude Code and 27.8 in Codex, an 11.1-point gap from the harness alone."; "With OpenAI's GPT-6 Luna it leads the field (25.9). With GLM-5.3-Flash it finishes 13th of 13 (27.8)"; "mini-swe-agent (#2 and #3)".
- (b) Publisher/date: BenchGen, read 8 Dec 2026 of the Harness-Bench public leaderboard. Same-model? 10 models × 7 harnesses. Task set: 300 tasks (274 general + 26 multimodal for 7 models), 20,454 evaluated runs. Headline lines quoted: "the top five harnesses sit within [1.0 point] (OpenCode 66.3 to Codex 65.3)"; "Claude Code is #1 of 7 for GPT-5.6 Luna and #7 of 7 for Kimi-K3, where OpenCode is #1"; "OpenCode is first (69.5) and Claude Code is last (60.0), 9.5 points behind" (Kimi-K3); "OpenClaw costs $0.153 a task on average… Nanobot costs almost three times as much ($0.435)".
- Status: **new as BenchGen re-reads; the underlying AA/Harness-Bench boards are known/other-lane** — marked "update/secondary". How read: curl raw HTML + built-in browser capture q04/q01. Confidence: **high** that BenchGen reports these readings; **medium** on the underlying boards (not opened in this lane).

### Session-Bench — coding-agent session-format survival (Reddit lead via built-in browser capture → GitHub primary)

- URL (primary source): https://github.com/jazzyalex/session-bench (report card https://jazzyalex.github.io/agent-sessions/bench/). Reddit lead: r/PiCodingAgent post found via built-in browser capture q19 ("New agentic benchmark: Session-Bench compares what 10 coding harnesses preserve after the work is done.").
- Publisher / who ran it; date: jazzyalex. Repo created 2026-08-13; v1 released 2026-10-08; v0.4 corrected 2026-08-23.
- Harnesses compared and models used; same-model comparison? 10–12 harness configurations (v1: DeepSeek Harness CLI, Pi, Copilot CLI, OpenCode CLI, Kimi Code, Claude Code CLI, OpenClaw, Codex CLI, Hermes, Claude Desktop Code, Antigravity, Cursor CLI). Model-agnostic by design (measures session files, not coding quality) — same-model question **n/a**.
- Task set and size; metric: short two-turn coding session per harness, 3 captured runs per row (v1); 31 metrics recomputed from published packets. Metric: recovery score (0–100) / gates cleared. Explicit scope line quoted: "The scores measure recovery of one synthetic workload from retained session files. They are not scores of coding quality, price, speed or vendor reliability."
- Headline result, raw source lines quoted (v1 table): "1 | DeepSeek Harness CLI | 96.9 | 3"; "2 | Pi | 96.4 | 3"; "6 | Claude Code CLI | 89.3 | 3"; "8 | Codex CLI | 87.5 | 3"; "12 | Cursor CLI | 78.1 | 3". v0.4 gates: "1† | Pi | 0.83.0 | 18 / 19"; "3† | Claude Code | 2.1.220 | 12 / 18"; "3† | Codex | 0.146.0 | 12 / 18".
- Status: **new**; how read: built-in browser capture q19 as discovery + gh repo view / README via API. Confidence: **high**.

### KennelBench — 18-release evolving-spec cost leaderboard (Bluesky lead → primary site)

- URL (primary source): https://www.kennelbench.pet/ ("Kennel Bench: coding agent cost leaderboard"). Found via Bluesky @jeremymorgan.com (2026-12-17): "A coding agent benchmark that looks like real work: build an API from a spec, then survive 18 releases of changing requirements, hidden tests, and a kill -9 mid-run. Every listed combo passed, so the leaderboard is really about cost."
- Publisher / who ran it; date: KennelBench operator (site footer/issue tracker). "Built 19 December 2026 from 29 runs."
- Harnesses compared and models used; same-model comparison? Listed combos are Claude Code 2.1.334 across languages/models (page supports 7 more harnesses: codex, deepseek, gemini, kimi, opencode, pi, qwen-code — "I'm too poor to test all permutations (about $5940 in tokens)"). Same-model harness comparison **not yet run** on the page as read; the board compares model×language combos inside (mostly) one harness — scope note: include with that caveat.
- Task set and size; metric: 1 API built from an OpenAPI spec, then 18 releases of changing requirements; hidden tests grade every release; Postgres; 100ms gate; new session per version, harness state wiped. Metric: releases passed (mean of complete runs), ties to cheaper; cost = list-price $ for a whole run. Per-combo pass counts are in page charts (not text-extracted); only the "Every listed combo passed" Bluesky line is quoted for the outcome.
- Headline result, raw source lines quoted: "Ranked by releases passed (mean of complete runs), ties to the cheaper. Cost is dollars at list price for a whole run."; "Kennel Bench supports 7 more harnesses (codex, deepseek, gemini, kimi, opencode, pi, qwen-code)."; "Built 19 December 2026 from 29 runs."
- Status: **new**; how read: Bluesky searchPosts (discovery) + curl primary page. Confidence: **medium** (structure high; per-combo scores chart-only, not extracted).

### Search-Engine-Bench — building search engines under resource budgets (Bluesky lead → GitHub primary)

- URL (primary source): https://github.com/VectorSpaceLab/Search-Engine-Bench (site search-engine-bench.github.io). Bluesky lead @tomaarsen.com (2026-12-15): "Kimi K3 (with Claude Code) built a search engine that found all 10 nearest neighbors for all 30 test queries. Yet it scored 0 points … That's one of 47 tasks in Search-Engine Bench, a new benchmark for coding agents"; "You can try the benchmark with Codex or Claude Code".
- Publisher / who ran it; date: VectorSpaceLab authors (named in the Bluesky post only by handle here — no personal names recorded per brief). Repo read 2026-12-23; task count 47 per the Bluesky post.
- Harnesses compared and models used; same-model comparison? Designed for multiple harnesses/providers/models; CLI default quoted on the repo page: "The default setting is Codex + OpenRouter + GPT-6 Luna (max)". Tutorial path uses Codex; the Bluesky example used Claude Code + Kimi K3. No completed cross-harness table extracted in this lane.
- Task set and size; metric: 47 tasks (per Bluesky post); held-out queries, fixed CPU/RAM(/GPU) budgets. Metric: task score (points) under resource constraints.
- Headline result, raw source lines quoted: "Search-Engine Bench evaluates whether coding agents can [build] search systems under fixed resource constraints. Tasks span query understanding, retrieval quality, efficiency, and compliance with task rules on held-out queries." (repo page, lightly joined across line breaks); Bluesky: "found all 10 nearest neighbors for all 30 test queries. Yet it scored 0 points".
- Status: **new**; how read: Bluesky searchPosts + curl GitHub repo page. Confidence: **medium** (design high; no cross-harness scores extracted).

### Flutter Bench — Google's Dart/Flutter CLI-agent benchmark (Bluesky/undercode lead → flutter.dev primary)

- URL (primary source): https://flutter.dev/flutterbench. Lead: Bluesky @undercode.bsky.social (2026-12-18): "Google's Flutter team has launched Flutter Bench (published at flutter.dev/flutterbench and mirrored on Kaggle), evaluating CLI coding agents across 14 real-world Dart and Flutter tasks."
- Publisher / who ran it; date: Google Flutter team. Baseline page: "FlutterBench baseline results · Flutter 3.50.0-0.1.pre · Dart 3.14.0-315.1.beta" (read 2026-12-23).
- Harnesses compared and models used; same-model comparison? Page evaluates "AI coding agents and models" (agent list in page charts, not text-extracted here). Same-model status **unclear** from text extract — marked scope-unclear per brief.
- Task set and size; metric: 14 tasks (per Bluesky lead) × K=5 independent trials ("K = 5 for this dataset: each task runs 5 independent trials"). Metric: Result Score = Outcome (65%) + Quality (35%), with 95% CIs; Pass^K; avg tokens; avg USD cost per full run.
- Headline result, raw source lines quoted: "This tool measures how effectively AI coding agents and models create applications using Flutter and Dart."; "Mean Result Score across tasks: Outcome (65%) + Quality (35%), shown with its 95% confidence interval (± 95% CI)."; "Average cost in USD to run the full benchmark once: the sum of each task's mean cost across trials." Per-agent scores are chart-rendered and were not text-extracted.
- Status: **new, scope unclear (agent-vs-model rows not text-extractable)**; how read: Bluesky searchPosts + curl flutter.dev page. Confidence: **medium** for design/method; **low** for any per-agent ranking (not extracted).

### agent-escape-bench — prompt-injection containment across 8 agent sandboxes (Bluesky lead → DEV primary)

- URL (primary source): https://dev.to/abdullah_khan_f3512e87a8c/i-ran-15-prompt-injection-escapes-against-8-ai-agent-sandboxes-heres-what-got-out-43hj and https://github.com/ab069/agent-escape-bench. Bluesky lead @getpacketai.bsky.social (2026-12-18): "New benchmark tests AI coding agent sandboxes against real prompt-injection attacks. Most popular setups fail to contain…"
- Publisher / who ran it; date: DEV.to author (handle in URL; no name recorded). Read 2026-12-23.
- Harnesses compared and models used; same-model comparison? Sandbox configs compared: Docker, SRT (sandbox-runtime), Codex sandbox (`codex sandbox -P :workspace`), gVisor, bubblewrap-style configs among 8 setups (full list in article tables). Model/agent held as the attacker harness per config — treated as config comparison, **n/a** for model.
- Task set and size; metric: 15 prompt-injection escape attacks, each first control-run without a sandbox (attacks that fail bare are excluded); fresh canaries per run. Metric: escapes blocked / leaked (points per config).
- Headline result, raw source lines quoted: "I ran 15 prompt-injection escapes against 8 AI agent sandboxes. Here's what got out."; "Passing your environment through is the most common leak."; "One fix came out of this run: Codex's workspace profile can write to system temp directories by design… That made Codex look 3 points worse than it is."; rerun command quoted: "python3 bench.py docker srt codex --root-parent ~/aeb-worlds".
- Status: **new**; how read: Bluesky searchPosts (discovery) + curl DEV.to article. Confidence: **medium** (method quoted; per-config score table is in the article but not fully text-extracted here).

### HarnessBench (nyosegawa) — 27 real-repo debugging issues, 4 harnesses (Bluesky lead → primary site)

- URL (primary source): https://nyosegawa.com/harness-bench/ (in Japanese; English summary line on page). Bluesky lead @ryonakae.com (2026-08-11) linking it.
- Publisher / who ran it; date: Nyosegawa (site owner). Experiments dated 2026-05-04 (official v2), 2026-05-22 and 2026-05-29 (supplemental) per page.
- Harnesses compared and models used; same-model comparison? Codex, Claude Code, Cursor Agent, Antigravity CLI × several models/efforts (18 displayed conditions). Same-model cells exist (e.g. GPT-5.5 across Codex/Cursor) but the headline comparison mixes model+harness — **partial**.
- Task set and size; metric: 27 real-repository debugging issues; deterministic hidden-test pass/fail (primary), wall time, tokens, cost estimates. Runs: 810 valid agent runs incl. supplemental (page figure as extracted).
- Headline result, raw source lines quoted: "HarnessBench compares Codex, Claude Code, Cursor Agent, and Antigravity CLI on the same 27 real-repository debugging issues. The primary score is deterministic hidden-test pass/fail"; "Top observed condition remains Codex / gpt-5.5 / xhigh 22/27 passed (81.5%)"; "New Claude Code / Opus 4.8 / xhigh supplemental condition: 14/25 valid runs passed (56.0%)"; "Cursor / Composer 2.5 fast lands in the middle of the main pack at 19/27".
- Status: **new** (note: distinct from the Harness-Bench board in the BenchGen entry above — different site/run; possible relation unclear, recorded as separate with that caveat). How read: Bluesky searchPosts + curl primary page. Confidence: **high** for quoted conditions.

### thoughtlesslabs harness benchmark (Bluesky-native announcement, no numbers yet)

- URL (primary source): Bluesky post by @thoughtlesslabs.bsky.social (2026-08-05T14:39:57Z), at://did:plc:7ndjxn3wn2fx2cfyqqe7e4ge/app.bsky.feed.post/3msdqzgwloj2r. No linked results page in the post text retrieved.
- Publisher / who ran it; date: thoughtlesslabs, 2026-08-05.
- Harnesses compared and models used; same-model comparison? List only: "1. codex - fine 2. opencode - fine 3. claude code - fine 4. cursor - fine 5. t3 - fine". Models/tasks/scores unstated.
- Task set and size; metric: unstated.
- Headline result, raw source line quoted: "the thoughtlesslabs harness benchmark is now available: 1. codex - fine 2. opencode - fine 3. claude code - fine 4. cursor - fine 5. t3 - fine"
- Status: **new (lead only — no measurement reported)**; how read: Bluesky searchPosts. Confidence: **low** (existence only).

### Mobile-use benchmark via Buddy (Reddit, via Lemmy mirror) — small, phone-OS tasks

- URL (primary source): the Reddit post itself. Post: https://www.reddit.com/r/ArtificialInteligence/comments/1x8elyo/mobileuse_benchmark_which_ai_model_is_fastest_at/ (2026-10-17, u/3amae404), via Lemmy post 53257629. Tool: Buddy (Claude Code / Codex / OpenCode operating an Android phone).
- Publisher / who ran it; date: Buddy author, 2026-10-17.
- Harnesses compared and models used; same-model comparison? **No** (models compared inside one phone-control app; two free OpenCode models included as rows). Models: Sonnet 5.5, Opus 5.5, GPT-6 Luna, Haiku 5.5, GPT-6.1 Sol, Space Bunny (OpenCode), Big Pickle (OpenCode).
- Task set and size; metric: 5 everyday phone tasks × 2 runs per model (OnePlus 12, apps reset, default effort). Metric: median seconds per task, successes /10.
- Headline result, raw source lines quoted: "5 everyday tasks, 2 runs per model, apps reset between runs, no approvals, default effort"; "Sonnet 5.5: 25 s, 10/10"; "Opus 5.5: 27 s, 10/10, fewest steps"; "GPT-6 Luna: 29 s, 7/10"; "Big Pickle (free, OpenCode): 112 s, 10/10".
- Status: **new (small)**; how read: Lemmy API full body. Confidence: **high** for quoted medians.

### Ponytail skill benchmark (Bluesky summaries; Reddit discussion via Lemmy)

- URL (primary source): Ponytail repo/author-run benchmark (not opened in this lane; traced via Bluesky). Bluesky @monlor.bsky.social (2026-12-04): "Ponytail 5, a 209K-star agent skill: date picker 335 lines -> 10. Author-run benchmark (Claude Code, 39 tasks x 5): code -53%, time -41%, cost -26%, tokens -45%, risky logic tested 68% -> 98%." Reddit discussion: r/ClaudeCode/comments/1wxx8uz (2026-10-05, u/we93) via Lemmy post 52746536 — discussion only, no numbers in the mirrored body.
- Publisher / who ran it; date: Ponytail author (author-run), summarised on Bluesky 2026-12-04.
- Harnesses compared and models used; same-model comparison? Claude Code with vs without the Ponytail skill — **yes** (single harness, skill on/off).
- Task set and size; metric: 39 tasks × 5 runs. Metrics: code volume, time, cost, tokens, risky-logic test coverage.
- Headline result, raw source line quoted: "Author-run benchmark (Claude Code, 39 tasks x 5): code -53%, time -41%, cost -26%, tokens -45%, risky logic tested 68% -> 98%."
- Status: **new**; how read: Bluesky searchPosts + Lemmy mirror (discussion). Confidence: **medium** (second-hand summary of an author-run test; primary repo page not opened).

### Macroscope code-review benchmark (Reddit lead → primary page) — model board, flagged scope-unclear

- URL (primary source): https://www.macroscope.com/benchmark ("MacroscopeBench tests whether code reviewers catch real bugs at the commits that introduced them."). Reddit lead: r/ClaudeCode/comments/1wq0y2d (2026-09-25, u/Gullible_Cobbler_195), via Lemmy post 52369129: "So 5.5 leads this code review benchmark, intersting to see gpt-6 sol with almost similar score at less than 1/3rd the cost".
- Publisher / who ran it; date: Macroscope. Page read 2026-12-23; Reddit post 2026-09-25.
- Harnesses compared and models used; same-model comparison? **Scope unclear:** the page lists models (Claude Opus 5.5/5.6, Sonnet 5.5/5.6, Fable 5.2, GPT-6.x Astra/Terra/Sol, DeepSeek V4.1 Flash…) run as code reviewers; whether each row is a distinct harness or one fixed reviewer scaffold is not stated in the extracted text. Included per brief ("if unsure, include and mark scope unclear").
- Task set and size; metric: bug-detection tasks at introducing commits; "Every model is run 3 independent times". Metric: Score (precision+recall), Recall, Precision, cost/task, median seconds/task.
- Headline result, raw source lines quoted: Reddit: "gpt-6 sol with almost similar score at less than 1/3rd the cost" (vs Opus 5.5); page definitions: "The detection rate of the known bugs within the benchmark dataset." / "The percentage of all bugs reported by the model across the full benchmark that an LLM judge determines to be valid bugs…" Per-model scores are chart-rendered; none quoted here.
- Status: **new, scope unclear**; how read: Lemmy mirror + curl primary page. Confidence: **low** for rankings (not extracted), **medium** for method.

### FrontierHarness Arena leaderboard (built-in browser capture) — update to known

- URL (primary source): https://arena.frontierharness.org/ (via built-in browser capture and-01). Known-list context: report-final.md §2/§7 counts FrontierHarness Eval v1.1/v1.0 and notes "FrontierHarness Arena is a 25-task re-score of v1.1 and is not counted as its own test." The capture shows a live arena board with community entries — recorded here as an **update to known**, not a new test.
- Publisher / who ran it; date: FrontierHarness. Capture read at arena.frontierharness.org (file and-01.txt in captures/).
- Harnesses compared and models used; same-model comparison? Board rows (all-models aggregate): Tunc CLI (community) 93.2%, Arcus 91.4%, angelX 89.4%, hya 89.4%, Andorra Code 88.8%, Suzent 87.9%, MindsHub Anton 85.7%, Hermes Agent 81.2%, mini-SWE-agent 81.0%, Maka 80.4%, KimiCode 80.2%, Codex CLI 79.6%, Claude Code 78.4%, Pi 78.2%, MiniMax Code 77.8%, OpenCode v1 77.4%, Oh My Pi 76.4%, DSH Minimal 75.2%, Antigravity CLI 72.2%, DSH Creator 72.0%, Exo 70.0% (pass rates; $/task alongside in capture).
- Task set and size; metric: arena task set (25-task re-score per known report); metric pass rate + average cost per task / cost per pass.
- Headline result, raw source lines quoted (built-in browser capture and-01.txt): "Andorra Code (community) 88.8% · $0.159"; "Pi 78.2% · $0.178"; "Oh My Pi 76.4% · $0.200"; "Codex CLI 79.6% · $0.198"; "Claude Code 78.4% · $0.286". Cost-per-pass table head: "01 Andorra Code (community) $0.180".
- Status: **update to known**; how read: built-in browser capture (arena.frontierharness.org full text, no wall). Confidence: **medium** (capture text; board is live/moving).

### HarnessTax / Arena (known) — social echoes only, no new numbers

- Known per report-final.md §6: "Arena HarnessTax… 7 models in Claude Code, Codex CLI and Pi on SWE-bench Lite and Terminal-Bench 2.0, 30 tasks each, 3 runs each. Quoted line: "Claude Code costs about twice as much as Pi ($1.33 vs $0.67)" for Fable 5 on SWE-bench Lite."
- D5 social echoes (for the record, no new measurement): built-in browser capture q18 (Google "harness tax" results incl. "the median harness tax was 1.33x, peaking at 5.1x" secondary summaries and X post by @tianyin_xu summarising the study); Bluesky @tomaarsen / others citing it indirectly. No primary re-read in this lane.
- Status: **known** (no new numbers claimed).

### Vibecode Benchmarks (Senko) — one-shot game builds across harnesses/models (Lemmy → primary site)

- URL (primary source): https://senko.net/vibecode-bench/. Lemmy post: lemmy.world post 49754041 (!localllama, creator @Eyekaytee, 2026-07-22) linking it.
- Publisher / who ran it; date: Senko Rašić (site byline; recorded as site credit only). Page read 2026-12-23.
- Harnesses compared and models used; same-model comparison? Mixed: models run in Claude Code, Codex, Pi, claude.ai chat, and local llama.cppchat (page lines e.g. "in Claude Code, xhigh effort · $2.32, 16.5min", "in Pi, OpenRouter, high effort · $0.57, ~10min", "in Codex, xhigh effort · $4.79, 22min"). Same-model harness isolates exist only where the same model appears in multiple harnesses — **partial**.
- Task set and size; metric: five games (RTS, Minesweeper, Voxel, Flying simulator, Sokoban — page now lists five; the Lemmy-era description listed four), each built one-shot. Metric per build: cost ($) and minutes (playable artifacts linked per test).
- Headline result, raw source lines quoted: "A running collection of coding-agent benchmarks: the same five games … built one-shot by various LLMs."; example rows: "in Pi, OpenRouter/Mistral, high effort · $0.04, ~20min"; "in Claude Code, xhigh effort · $14, 47min". No aggregate ranking is published on the page text; per-build rows only.
- Status: **new**; how read: Lemmy API search result + curl primary page. Confidence: **medium** (collection exists with per-build cost/time; no scored leaderboard extracted).

### Goose AGENTS.md compliance test — 19 models × 2 harnesses (Lobsters → primary blog)

- URL (primary source): https://blog.goose.love/posts/agents-md-benchmarks/ ("I prompted 19 models 220 times to find out which one understood consent", 2026-12-07). Lobsters story: https://lobste.rs/s/l0g9fr (submitter @blyxyas, score 1, 4 comments), found via tag JSON /t/ai.json.
- Publisher / who ran it; date: blog.goose.love author, 2026-12-07.
- Harnesses compared and models used; same-model comparison? **Yes for the harness contrast:** OpenAI models called inside Copilot vs inside Codex ("The results are curiously different to OpenAI's models when called inside Copilot"); Claude/Gemini/GPT/Grok/MAI models via Copilot. 19 models, low + high reasoning. Behavioural compliance test (does the agent obey an AGENTS.md consent policy), not coding correctness.
- Task set and size; metric: 5 prompts × models × efforts = 220 prompts total. Metric: 0–4 compliance scale per prompt ("if a model scores 4 on all 5 benchmarks, that means that the model has "perfect" compliance").
- Headline result, raw source lines quoted: "I prompted 19 models 220 times to find out which one understood consent"; "For AGENTS.md compliance, Claude > Gemini > Codex (GPT) > Grok > MAI."; "I tested 9 GPT models (4 being tested twice), but only 2 Grok models."
- Status: **new**; how read: Lobste.rs tag JSON + story JSON (comments) + curl primary blog. Confidence: **medium** (ordinal summary quoted; per-model table is chart/table-rendered — not fully extracted).

### Requesty coding benchmark (Bluesky → Agents Daily summary of primary)

- URL (primary source): requesty.ai (via Agents Daily archive https://agentsdaily.dev/archive/deepseek-v4-1-flash-1214-ties-for-4th-of-36-on-requesty-coding-benchmark, 2026-12-17). Bluesky leads: @agentsdaily.bsky.social, @esiahkapinga.bsky.social (2026-12-16).
- Publisher / who ran it; date: Requesty (vendor benchmark); summarised by Agents Daily 2026-12-17.
- Harnesses compared and models used; same-model comparison? 36 models (leaderboard of models; harness fixed by Requesty — model board in a coding-agent setting). **Scope unclear** for harness comparison; included as a social-reported measured comparison with that flag.
- Task set and size; metric: 129 real Go backend tasks. Metric: solved count/%, $ per solved task.
- Headline result, raw source lines quoted: "Requesty says DeepSeek V4.1 Flash 1214 solved 113 of 129 real Go backend tasks (87.6%), tying Claude Sonnet 5.5 and GPT-6 Astra for 4th of 36 models."; "The run cost $14.86, or $0.132 per solved task".
- Status: **new, scope unclear (model board)**; how read: Bluesky searchPosts + curl Agents Daily archive page. Confidence: **medium** (primary requesty.ai page not opened).

### Perplexity for Engineering vs Copilot Fusion / Claude Code (Bluesky news echoes of Artificial Analysis) — known board, social update

- URL: Artificial Analysis Coding Agent Index coverage via Bluesky news posts (e.g. @gazewire.com 2026-12-20; @thenewstack.io 2026-12-18/19/21/22; @zubiqo.bsky.social 2026-12-18). Extra primary trace: the claimed index values are second-hand here.
- Publisher / who ran it; date: Artificial Analysis (board); news echoes Dec 2026. Known-list §6 already covers the AA coding-agents index (Pi rows; pair pages unread there).
- Harnesses compared and models used; same-model comparison? Perplexity for Engineering (Gemini 4 Carbon + Claude Opus 5.5 mixed) vs GitHub Copilot Fusion vs Claude Code/Antigravity — **no** (different model mixes).
- Task set and size; metric: AA Coding Agent Index (composite). Metric: index points, $/task.
- Headline result, raw source lines quoted: "Perplexity's coding agent matches GitHub Copilot Fusion's 60 score on the Artificial Analysis index but averages $10.92 per task, 2.6 times the rival's $4.13 cost." (@gazewire.com); "Its CLI hit 60.2 on the Artificial Analysis index with Gemini 4 Carbon and Claude Opus 5.5. That 0.1-point edge over GitHub Copilot Fusion relies on pairing two frontier models." (@zubiqo.bsky.social); conflict-grade note: 60 vs 60.2 for the same product across the two posts — both recorded.
- Status: **update to known** (new entrants on a known board, via social); how read: Bluesky searchPosts. Confidence: **low-medium** (news-bot posts; AA primary not opened in this lane).

### Lobsters (negative result, recorded)

- Searches run (curl HTML, HTTP 200): "coding agent benchmark", "Claude Code", "Codex", "harness benchmark", "SWE-bench agent", "oh-my-pi" (0 story blocks — smallest page, 4,955 bytes, consistent with no hits), "OpenCode", "Aider", "Terminal-Bench", "AI coding agent comparison", "mini-SWE-agent", "OpenHands". Tag JSON: /t/ai.json, /t/vibecoding.json (works; /t/coding.json errored). Built-in browser capture q22 (Google site:lobste.rs) returned **0 results** — consistent.
- Only in-scope Lobsters find: the Goose AGENTS.md story above (via /t/ai.json). No Lobsters story reporting a measured ≥2-harness coding comparison was found. Lobsters search HTML via curl returned story lists (parser-verified `data-shortid` blocks) that were near-identical recent-story lists across queries — treated as weak evidence and not over-claimed; the tag-JSON route is the reliable one.
- Status: **known** (Lobsters essentially empty for this topic in the window searched).

### Discord / Telegram public archives (probes recorded)

- Discord: https://discord.com/invite/opencode returns HTTP 200 with server name/member count only ("Join the OpenCode community on Discord. | 103009 members") — no message archive is publicly readable without joining/logging in. No Discord-sourced benchmark numbers obtained. 
- Telegram: https://t.me/s/opencode returns HTTP 200 but resolves to an aggregator channel ("aion.ly | chatcode.dev – Telegram"); keyword scan for benchmark/harness/SWE-bench/Terminal-Bench found 3 incidental lines (game-build news), no harness comparison. https://t.me/s/claudecode redirects to a contact page ("Telegram: Contact @claudecode"). No Telegram-sourced numbers obtained.
- Status: **known/negative** — recorded so other lanes do not repeat the probes.

---

## (a) Leads found but could not open (exact errors)

- Reddit direct: `https://www.reddit.com/r/ClaudeAI/search.json?q=…` → HTTP 403, 189,908-byte login/theme-beta HTML (not JSON). `https://old.reddit.com/r/ClaudeAI/search.rss?q=…` → login page HTML, title "Welcome to Reddit" / "Log in or sign up".
- PullPush free-text: `https://api.pullpush.io/reddit/search/submission/?q=oh-my-pi+benchmark&size=25` (and 8 further `q=` variants) → repeated `TimeoutError: The read operation timed out` / `curl: (28) Operation timed out after 30005 milliseconds with 0 bytes received` at 30s and 60s timeouts. Author-scoped queries DID work intermittently (e.g. `?author=DonkeyTheKing&size=2` → HTTP 200, 15,274 bytes, 2 posts) while `?author=FongSio&size=3` and `?subreddit=ClaudeCode&author=_rover_dev&size=3` returned `{"data":[],"metadata":{},"error":null}` HTTP 200 (empty — likely indexing gaps, recorded as-is).
- Arctic Shift: `https://arctic-shift.photon-reddit.com/api/posts/search?query=oh-my-pi` and `?query=test&limit=2` (retried) → HTTP 500, body exactly `{"data": null, "error": "Technical difficulties"}`.
- Bluesky public host: `https://public.api.bsky.app/xrpc/app.bsky.feed.searchPosts?q=…` → HTTP 403 "403 Forbidden" page. Workaround (not a bypass): the same XRPC method on `https://api.bsky.app/…` → HTTP 200 JSON.
- Mastodon: `https://mastodon.social/api/v2/search?q=…&type=statuses` → HTTP 200 `{"accounts":[],"statuses":[],"hashtags":[],"collections":[]}` for every query; same empty result on infosec.exchange, universeodon.com, fosstodon.org. Account search (no type filter) does return accounts. Status search without auth appears disabled/empty.
- X: `https://xcancel.com/search?q=…` → "XCancel service is suspended."; `https://xcancel.com/cline/status/2082544250148057240` → HTTP 451, same suspended page. `https://nitter.net/cline/status/2082544250148057240` → HTTP 200 page with meta description "nitter.net is offline." `https://nitter.poast.dy/…` → HTTP 000 (no response). X post 2082544250148057240 (Cline) therefore read only via Bluesky quotes. Built-in browser capture INDEX also records: "SKIP x.com/search: redirected to the login wall, no sign-in" and "SKIP reddit.com … the built-in browser refuses the site under access policy".
- 8090.ai write-up URL from capture q04: `https://www.8090.ai/research/same-model-different-harness-coding-agent-results` → HTTP 404 "This page could not be found." (curl). The arXiv primary (2608.26218) was read instead.
- DEV.to guessed slug for the capture-q04 "Same Model, Different Coding-Agent Harness" post: `https://dev.to/gabrielanhaia/same-model-different-coding-agent-harness-scores-mostly-held-cost-moved-up-to-3x-3h4k` → HTTP 404 "Page Not Found" (guessed slug; correct slug not located — headline only via capture: "Scores Mostly Held, Cost Moved Up to 3x").
- Kimchi blog (capture q04 slug `…/same-model-different-harness-coding-agent-benchmark`) → soft-404 page ("404 / This page has fermented away", HTTP 200 wrapper). Correct slug found via the site blog index: `/blog/same-model-different-harness-terminal-bench` (read; numbers above).
- BenchGen guessed slug `https://benchgen.com/blog/best-coding-agent-harness` → 1,306-byte stub page (no article). Correct slugs found via blog index: `/blog/coding-agent-harness-benchmark-2026`, `/blog/harness-benchmark-leaderboard-2026` (read).
- Medium post from capture q04 ("Same Model. Different Harness. 68% to 88%. — Medium · Aditya Inamdar", eight harnesses, same 25 tasks, 68%→88%) — URL not in capture text beyond title; Bluesky/Lemmy searches for it returned 0; **not opened, numbers not claimed** beyond the capture snippet itself.
- AutoDev Studio full benchmark page + Stet full scorecard + Agent Arena raw-data section: beyond the Lemmy mirror body extracts retrieved (mirror truncates); reddit.com permalinks recorded above for lanes with browser access.
- Cline self-improvement X post image (screenshot in Bluesky embed) not OCR'd; Terminal-Bench version/task count for that run rest on the later Bluesky summary only.
- Lobste.rs via built-in browser: capture INDEX records "SKIP lobste.rs/search: bot-check page ("Making sure you're not a bot!"), not bypassed" — curl search HTML did answer (HTTP 200), but lists looked query-insensitive; tag JSON used instead.

## (b) Search queries / APIs used (so others do not repeat them)

Reddit-direct (failed, see leads): www.reddit.com/r/ClaudeAI/search.json (q=harness+benchmark, q=test), old.reddit.com search.rss. PullPush (api.pullpush.io/reddit/search/submission/): q="oh-my-pi benchmark", "oh-my-pi", "harness benchmark", "coding agent benchmark", "Terminal-Bench harness", "same model different harness", "Pi vs Claude Code benchmark", "opencode benchmark", "Composio harness" (all timeout); author=DonkeyTheKing (worked), author=FongSio, subreddit=ClaudeCode+author=_rover_dev (empty). Arctic Shift: query=oh-my-pi, test.

Lemmy (lemmy.world/api/v3/search?type_=Posts; then /api/v3/post?id= for full bodies): q="coding agent benchmark", "Claude Code benchmark", "oh-my-pi", "harness benchmark", "Terminal-Bench", "Codex vs Claude Code", "oh-my-pi benchmark", "opencode benchmark", "aider benchmark", "mini-SWE-agent", "SWE-agent benchmark", "OpenHands benchmark", "Goose Crush Amp", "harness comparison coding", "Composio harness", "FrontierHarness", "Vals harness", "Artificial Analysis coding agents", "Cline benchmark harness", "Kimi Code benchmark", "Pi vs Claude Code", "senko vibecode", "Benzi harness", "Freehand harness", "KennelBench", "Search-Engine-Bench", "Requesty coding benchmark", "Ponytail benchmark", "checkmate Claude Code plugin benchmark", "Same Model Different Harness", "Kimchi harness 13-point", "8090 harness", "Lewis same model harness", "Benchgen harness 14", "Medium Aditya harness 68% 88%", "Surge harness benchmark 100 tasks", "TestDino harness overhead", "Stet GPT-5.5 Opus 56 tasks", "Live-SWE-Agent 72.0", "Cline 10/10 Codex Kimi", "87/100 Gemma OpenCode", "past.dev Claude Code 89.7", "Session-Bench 10 coding harnesses", "Session-Bench coding harness". Full-body fetches (lemmy.world post ids): 48608430, 48611118, 46305914, 49754041, 49965624, 51112125, 51736979, 52369129, 52567956, 52608683, 52696789, 52857053, 53044110, 53257629, 53360780, 53533106 (+ origin mirror lemmy.durstig.online ap_ids in raw JSON).

Bluesky (api.bsky.app/xrpc/app.bsky.feed.searchPosts; public.api.bsky.app 403s): q="coding agent benchmark", "Claude Code benchmark", "oh-my-pi", "Oh My Pi benchmark", "Codex benchmark harness", "Terminal-Bench agent", "Pi coding agent", "harness benchmark SWE-bench", "Cline harness Terminal-Bench 88.8", "Freehand harness benchmark", "KennelBench coding agent", "Flutter Bench coding agent", "Microsoft Freehand Codex Claude Code benchmark", "thoughtlesslabs harness benchmark", "HarnessBench nyosegawa", "agent-escape-bench sandbox", "Kimi K3 recursively self-improve Cline harness", "Freehand beats Codex Claude Code Gemini CLI 5.1 points", "Session-Bench coding harness", "least code 20 harnesses LocalLLaMA", "87% Gemma OpenCode 75% coding agent", "kimchi.dev harness 13-point 89 tasks", "88% harness 25 tasks Aditya", "Surgehq benchmarked coding agent harnesses 100", "benchgen 14 harnesses 11 points".

Lobste.rs: search HTML (lobste.rs/search?what=stories) q="coding agent benchmark", "Claude Code", "Codex", "harness benchmark", "SWE-bench agent", "oh-my-pi", "OpenCode", "Aider", "Terminal-Bench", "AI coding agent comparison", "mini-SWE-agent", "OpenHands"; tag JSON: /t/ai.json, /t/vibecoding.json, /t/coding.json; story JSON /s/l0g9fr.json.

Mastodon (api/v2/search?type=statuses): mastodon.social q="coding agent", ""Claude Code" benchmark", "oh-my-pi", "Terminal-Bench", "SWE-bench harness"; infosec.exchange/universeodon.com/fosstodon.org q="Claude Code benchmark" (all empty).

GitHub (gh, read-only): search repos "freehand agent harness", "Session-Bench" coding; repo view/readme for family-digital/one-tool-agent, jazzyalex/session-bench, oooscoos/Benzi.

Primary-page curl traces: entelligence.ai GLM-5.2 blog; varianttech.net/benchmark; github.com/oooscoos/Benzi; macromscope.com/benchmark; senko.net/vibecode-bench; merlinhu1.github.io/token-optimization-research; blog.goose.love AGENTS.md post; thenewstack.io/bash-only-agent-harness; kennelbench.pet; github.com/VectorSpaceLab/Search-Engine-Bench; dev.to agent-escape-bench article; flutter.dev/flutterbench; nyosegawa.com/harness-bench; github.com/seeyaSisyphus/cyberslots (multi-engine client, no benchmark numbers — excluded); agentsdaily.dev Requesty archive; testdino.com/blog/harness-overhead-benchmark; surgehq.ai/blog/benchmarking-coding-agent-harnesses; arxiv.org/abs/2608.26218 + /abs/2612.02442 + /html/2612.02442v2; kimchi.dev/blog (index + same-model-different-harness-terminal-bench + deepseek-harness-vs-kimchi-terminal-bench); benchgen.com/blog (index + 2 articles); pyvren.com/blog/freehand-agent-harness-benchmark-index; prarena.ai (PR-merge leaderboard — seen, not entered: success-rate board over merged PRs, no harness-isolation; flag for other lanes if wanted).

Built-in browser captures read in full for this lane: q01, q02, q03, q04, q05, q06, q10, q12, q18, q19, q20, q56, and-01 (+ INDEX.txt walls). Other q-files (q07–q09, q11, q13–q17, q21–q31, q40–q55, q57, adv-*, and-*) were listed/grepped for social leads (cline/88.8 grep) but not mined per-item in this lane.
