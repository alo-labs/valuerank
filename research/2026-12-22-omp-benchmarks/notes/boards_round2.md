# Pi and Oh My Pi (OMP) on public boards: round 2 gap-filling pass

Research date: 2026-12-22. Scope: the leaderboards and aggregators left open after round 1 (leaderboards.md, community_benchmarks.md, project_benchmarks.md, papers_aggregators.md), plus primary sources that round 1 saw only through secondary write-ups. Items already covered in round 1 are cited here only where this pass confirms, corrects or extends them.

Naming. "Pi" = Mario Zechner's minimal terminal coding agent (badlogic/pi-mono, pi.dev, npm @mariozechner/pi-coding-agent). No page in this pass links github.com/earendil-works/pi (round 1's HarnessTax page does). "OMP" = Oh My Pi (can1357/oh-my-pi, omp.sh). Boards use the labels "Pi", "Pi Agent", "oh-my-pi" and "Oh My Pi". No page here names a repository, so identity with the GitHub projects is a name match, not confirmed. pi-freehand (seandavi) was not seen on any board. The HF Space changelog mentions an unreleased harness named "Freehand" (2026-12-05), with no link to that repo.

Access. curl from the sandbox to huggingface.co and tbench.ai was refused by the agent proxy (CONNECT 403) on 2026-12-22, so every Hugging Face, tbench.ai, Arena, Databricks, Runta and AA item below came through WebFetch or WebSearch. WebFetch returns a small model's extraction, not raw files or JSON. Quoted text is verbatim per that extraction but was not checked against raw HTML. Where a table had no headers, the row-to-harness mapping is the extraction's inference and is marked as such. Chart-only values could not be read. Reddit and Hacker News were not accessed (as in round 1).

Changes to round 1, in brief:
1. HF Space (joelniklaus/harness-leaderboard): the "OMP absent" statements in leaderboards.md (KQ1, KQ4) are superseded. The Space README lists "oh-my-pi" among 25 harnesses (audit dated 2026-12-19). The round-1 absence came from a 2026-11-07 secondary write-up that predates the listing. Its OMP scores are still not retrieved.
2. FrontierHarness: the Pi 57.7% and OMP 57.3% figures come from the mer.vin secondary write-up. The primary Runta post names Pi in a "highest pass rate, 61.9%" sentence, which conflicts with mer.vin (see KQ4). The Runta post gives no exact version strings, so the Pi 1.4.0 and Oh My Pi 18.12.6 versions in round 1 are secondary-only. The "not independent" statement that mer.vin attributes to the article was not found in the primary text.
3. Databricks: AgentConn's "Opus 4.8 via Pi approximately $0.74/task versus $1.94/task through the native harness" is not in the primary post's prose. The $1.94 Opus 4.8 figure is there, with no harness label.
4. Artificial Analysis: round 1 had no AA Pi numbers. Two AA comparison pages now give same-model rows (KQ1).
5. The owner question in round 1 (joelniklaus vs the harness-hub Space name) is reconciled by the README: owner "Joel Niklaus", Space namespace "harness-hub".

## KQ1. Does Artificial Analysis list OMP, and what are the same-model Pi, Claude Code and Codex numbers?

### Takeaway
AA has no Oh My Pi entry on its hub, harness legend, comparison pages, or at its oh-my-pi URL (client error). Plain Pi is on the hub and in two comparison pages with same-model rows for GLM-5.3-Flash and GPT-6 Luna (Max) against Claude Code and Codex. On GLM-5.3-Flash, Pi (index 30) trails Claude Code (39) and leads Codex (28). On GPT-6 Luna (Max), Pi (21) trails Claude Code (22) and Codex (26). Pi is the cheapest of the three per task in both pairs.

### Cited Findings
- AA hub, "Coding Agent Index vs. Cost per Task by Harness" legend (index v2.1; no page date): 15 harness names: Codex, mini-swe-agent, Grok Build, Muse Code, OpenCode, Claude Code, DSH, Mistral Vibe, Pi, Bob Shell, GitHub Copilot, ZCode, Kimi Code CLI, Devin CLI, Qwen Code. No OMP, "Oh My Pi" or other "Oh My" entry. [AA coding agents hub](https://artificialanalysis.ai/agents/coding-agents) (WebFetch extraction)
- AA comparison "Claude Code vs Pi": only two harness entries, Claude Code and Pi; no OMP. Its headline pairing is Claude Code with Claude Fable 5.2 (Xhigh), index 58, against Pi with GLM-5.3-Flash, index 30. That is a cross-model pairing, not a same-model comparison. [claude-code-vs-pi](https://artificialanalysis.ai/agents/coding-agents/comparisons/claude-code-vs-pi) (WebFetch extraction)
- AA comparison "Codex vs Pi": only Codex and Pi entries; no OMP. [codex-vs-pi](https://artificialanalysis.ai/agents/coding-agents/comparisons/codex-vs-pi) (WebFetch extraction)
- Same-model rows on AA (index = Coding Agent Index v2.1; FC = FrontierCode-AA 2.0; TB = Terminal-Bench 4.1; SWE = SWE-Atlas-QnA-AA; cost and time are per-task averages; time is mean wall-clock):

| Model (effort) | Harness | Index | FC | TB | SWE | Cost/task | Time/task | Tokens/task | Page |
|---|---|---|---|---|---|---|---|---|---|
| GLM-5.3-Flash (max) | Claude Code | 39 | 19 | 42 | 56 | $0.58 | 1.1 h | 14.8M | claude-code-vs-pi |
| GLM-5.3-Flash (max) | Pi | 30 | 15 | 27 | 47 | $0.41 | 57.5 min | 11.4M | both |
| GLM-5.3-Flash (max) | Codex | 28 | 15 | 22 | 47 | $0.59 | 1.5 h | 18M | codex-vs-pi |
| GPT-6 Luna (Max) | Claude Code | 22 | 22 | 10 | 34 | $0.18 | 23.0 min | 9.2M | claude-code-vs-pi |
| GPT-6 Luna (Max) | Pi | 21 | 19 | 8 | 36 | $0.11 | 18.9 min | 5.59M | both |
| GPT-6 Luna (Max) | Codex | 26 | 24 | 15 | 38 | $0.19 | 23.5 min | 10.1M | codex-vs-pi |

  - The Pi rows are labelled "Pi" on the pages. The Claude Code and Codex rows are unlabelled in the extraction (the tables have no headers); their assignment is the extraction's inference. It matches Benchgen's rounded AA values (round 1, T4: GLM Claude Code 38.9, Pi 29.8, Codex 27.8; GPT-6 Luna Codex 25.9, Claude Code 22.2, Pi 21.2), so the mapping is likely right but was not checked on the live page.
  - The Codex page's flagship row, GPT-6.2 Astra (Max), has index 53 (FC 42, TB 64, SWE 55), $5.12 per task, 25.1 min, 4.67M tokens. It is a cross-model row.
- Method, as stated on the AA comparison pages: cost is per-token API spend at current rates, averaged per task; time is mean wall-clock per task (one section calls it "active agent runtime"); the index is an equal-weight mean of the three sub-scores (my arithmetic: all six same-model rows reproduce the rounded mean, e.g. Pi GLM (15+27+47)/3 = 29.7, shown as 30). No task count, repeat count, harness version or hardware is given on these pages. The pages warn that prompt-cache hit rates depend on provider routing and can change effective cost. A methodology page exists at https://artificialanalysis.ai/methodology/coding-agents-benchmarking (found in search, not fetched). Benchgen describes AA's index as three runs per task (round 1; my arithmetic: about 966 runs per harness per model).
- AA oh-my-pi page, https://artificialanalysis.ai/agents/coding-agents/oh-my-pi: WebFetch returned a client error; nothing retrieved. A search for "Artificial Analysis coding agent index Oh My Pi OMP" returned AA pages for Pi (https://artificialanalysis.ai/agents/coding-agents/pi), opencode-vs-pi, the mirror page and localized hubs. No OMP page.

### Inferences
- AA carries no OMP entry, so no AA same-model OMP comparison exists.
- On AA's two same-model pairs, Pi is cheapest but not highest on index. Against Claude Code it is 9 points lower on GLM-5.3-Flash and 1 point lower on GPT-6 Luna (Max). Against Codex it is 2 points higher on GLM and 5 points lower on GPT-6 Luna. On Terminal-Bench 4.1 Pi is below Claude Code on GLM (27 vs 42) and above Codex (27 vs 22).
- Pi's cost advantage holds in both pairs: $0.41 against $0.58 and $0.59 on GLM; $0.11 against $0.18 and $0.19 on GPT-6 Luna.

### Gaps
- The AA Pi page (https://artificialanalysis.ai/agents/coding-agents/pi) failed in round 1 and was not retried this pass.
- Row attribution rests on headerless tables; the live tables were not checked.
- The provider or routing behind the Claude Code GLM-5.3-Flash row is not stated. This matters for reading its 39.
- The AA methodology page was not read: task counts and per-harness settings are unknown.

## KQ2. Official Terminal-Bench leaderboard (tbench.ai): any Pi or OMP entry?

### Takeaway
Unresolved. The official tbench.ai pages could not be read: curl was refused by the proxy, and round 1's WebFetch returned blank rows. The best indirect evidence is a February 2026 analysis of the public Terminal-Bench 2.0 submission data (27 submissions), which shows no visible Pi or OMP label. The label list is partial, so this is weak evidence. A Pi and an OMP entry do appear on a third-party board that runs Terminal-Bench 2.1 through Harbor (KQ3). That is not the official board.

### Cited Findings
- tbench.ai/leaderboard: curl refused by the proxy (CONNECT tunnel 403) on 2026-12-22. Round 1 WebFetch of https://tbench.ai/leaderboard and https://www.tbench.ai/leaderboard/terminal-bench/2.1 returned blank rows with no entry names. Not re-fetched this pass.
- Simon Willison gist, [github gist 3bff274](https://gist.github.com/simonw/3bff274abcbbbf8766e9437a542db248) (stored copy 2026-12-19 00:12 UTC; WebFetch extraction). An analysis README stamped 2026-02-27 (Showboat 0.6.0). Its download.py pulls result.json files from a Hugging Face leaderboard dataset, which the extraction does not name. Scope: 10,947 trials, 27 submissions, 89 tasks; run dates 2025-11-13 to 2026-02-22. Labels visible in the extraction: Droid, Simple-Codex, Terminus-KIRA, Terminus2, Mux, Judy, OpenCode, ClaudeCode (paired with GLM-4.7). Top entry: Droid with GPT-5.3-Codex, 344 of 445 trials passed, 77.3%. The extraction reports that "Pi" and "OMP" do not appear in the visible README, download.py or loader.py. tb2.db is truncated in the gist view, so it was not checked.
- Round 1 (community_benchmarks.md KQ2; Mario Zechner's post, 2025-11-30) describes a pi + Claude Opus 4.5 Terminal-Bench 2.0 run that was unfinished at posting and "eligible for submission". The gist's run dates begin 2025-11-13, so the run's timing overlaps. Whether it was submitted, and under which label, is unresolved.
- Submission route: https://www.tbench.ai/docs/submitting-to-leaderboard (found in search; not fetched).
- A second Pi Terminal-Bench adapter exists under another owner, latent-variable: https://cdn.jsdelivr.net/gh/latent-variable/pi-terminal-bench@main/README.md and https://pi.dev/packages/@latent-variable/pi-terminal-bench?page=7 (search results; not read). Its relation to badlogic/pi-terminal-bench is unknown.

### Inferences
- The gist's visible labels are a subset of the 27 submissions, so the absence of Pi is weak evidence.
- Any official Pi entry would have to be confirmed on tbench.ai itself. The HF board's Pi entries (KQ3) are third-party runs and do not count as official entries.

### Gaps
- Official tbench.ai rows (2.0, 2.1, 4.1) could not be read with the tools available.
- The Harbor HF dataset (harborframework/terminal-bench-2-leaderboard) was not re-checked this pass. Round 1 found it at 445 rows with no agent column. Curl to its tree API was refused, and a WebFetch of that API was not attempted.

## KQ3. Harness Leaderboard (HF Space joelniklaus/harness-leaderboard): does it include OMP?

### Takeaway
Yes, per the Space's own README and changelog. The board lists "oh-my-pi" as one of 25 harnesses, next to "Pi". Pi-derived entries also appear: Oppi in the README, and oppi-v2 and pi19 in the changelog. This corrects round 1 (see the changes list above). The board's OMP scores could not be retrieved. The results sit in a storage bucket, and the page is JavaScript-driven. No OMP-versus-Pi number from this board is available.

### Cited Findings
- README ([WebFetch, README.md](https://huggingface.co/spaces/joelniklaus/harness-leaderboard/resolve/main/README.md); cites a 19 Dec 2026 audit): "Harnesses (25)": Claude Code, Codex, Pi, OpenCode, Hermes Agent, mini-swe-agent, Kimi Code, Qwen Code, OpenClaw, DeepSeek Harness, Grok Build, fx, oh-my-pi, Antigravity CLI, Mistral Vibe, ZCode, Reasonix, Copilot CLI, Cline, OpenHands SDK, Oppi, Bionic, goose, MiniMax Code, Crush.
- README models: GLM-5.3-Flash; DeepSeek-V4.1-Flash (low and high effort); Flint (default effort); Inkling 2 Mini (max); Qwen4 35B-A3B (high). Benchmarks: Terminal-Bench 2.1 and DeepSWE v1.1, "run with Harbor on Hugging Face infrastructure"; some DeepSeek trials used volunteer-lent servers. DeepSWE "went offline on 2026-10-23".
- README scoring: headline "macro-average resolve rate across benchmarks" with a 95% CI; three tries per task; infrastructure failures retried, and runs that still fail dropped and reported separately; a pass does not count if the agent could see the answer (hidden tests or reference solution); harnesses whose paired-difference bootstrap 95% interval includes 0 share a rank; reliability = solved on all three tries against solved at least once. 114,658 scored trials in the 19 Dec 2026 audit.
- README owner: "Joel Niklaus"; publisher "Hugging Face"; Space namespace "harness-hub"; citation co-author "Younes Belkada".
- CHANGELOG ([WebFetch, CHANGELOG.md](https://huggingface.co/spaces/joelniklaus/harness-leaderboard/resolve/main/CHANGELOG.md); latest entry v0.1.20, dated 2026-12-20; the first 100,000 of 120,000 characters were read). OMP and Pi entries, verbatim per the extraction:
  - Unreleased (change 2026-11-07): "oh-my-pi, a fork of Pi with more tools and its own way of summarizing long histories."
  - v0.1.19 (2026-12-18): "New hidden harnesses ompi and ompi-gate (2026-12-15)." Both are on the oh-my-pi base. "Hidden" means not yet public.
  - v0.1.19: "Pi 1.9.1, the newest installable Pi, is registered as its own harness `pi19`" (change 2026-12-14).
  - v0.1.19: `oppi-v2`, Pi 1.2.0 base, "with its own staged release" (change 2026-12-09).
  - v0.1.18 (2026-12-17): "New harness: Oppi (2026-12-17)", on the Pi 1.2.0 base.
  - No harness removed or renamed. The only deprecation is a model (Ripple-65B-Preview, 2026-12-12).
  - "New harness in preparation: Freehand (2026-12-05)" (v0.1.16, not public). No link to seandavi/pi-freehand is shown.
  - An "Arena ballot" of 58 harnesses (v0.1.19, change 2026-12-16) is ballot-only and not on the public board.
- App code ([WebFetch, space/app.py](https://huggingface.co/spaces/joelniklaus/harness-leaderboard/raw/main/space/app.py); stored copy 2026-11-05 21:20 UTC): results are read from a storage bucket. The runs/ folders hold run.json and trials-*.jsonl / status-*.json files; index/public.json holds the last published board. The harness list comes from config.harnesses(), which is not in the file. No separate OMP dataset is referenced.
- Space tree ([HF API tree, main](https://huggingface.co/api/spaces/joelniklaus/harness-leaderboard/tree/main); stored 2026-11-13 08:03 UTC): top level includes LAB_NOTEBOOK.md (367,601 bytes), CHANGELOG.md, uv.lock, and the directories docs, hlb, scripts, space and tests. space/ contains app.py (50,360 bytes) and static/, whose contents were not listed.
- Round 1 secondary write-up ([Pillitteri, 2026-11-07](https://pasqualepillitteri.it/en/news/30849/harness-leaderboard-coding-agent-harness-ranking)): Pi 49.4%, Claude Code 49.2%, Codex 44.5%, mini-swe-agent 51.4%, no OMP row. It reports three open models and DeepSWE v1.1 scores. The README says DeepSWE went offline on 2026-10-23, so that write-up's DeepSWE component may come from an earlier snapshot (unresolved).

### Inferences
- Two third-party boards now list Pi and OMP as separate rows on the same open-model set: FrontierHarness (with numbers, KQ4) and this board (without retrievable numbers). This board is the more continuously maintained of the two.
- Round 1's "OMP absent" is best read as a snapshot effect. The 2026-11-07 write-up predates the oh-my-pi listing.
- Inference, not verified: OMP runs on this board may go through Harbor, as the Pi adapter does. The README says Terminal-Bench runs go through Harbor, but does not name OMP's adapter.

### Gaps
- No OMP or Pi score from this board. The page is JavaScript-only and the results are in a bucket whose name is not visible. Not read: LAB_NOTEBOOK.md (367 KB, which may hold per-harness results), space/static/ contents, and the last 20,000 characters of the CHANGELOG (older history).
- If the bucket is public, index/public.json would hold the published board. That was not checked.
- The README gives no version for oh-my-pi, and the changelog gives none either.

## KQ4. Primary FrontierHarness and Databricks sources, and the remaining aggregators

### Takeaway
The Runta primary post confirms Pi and Oh My Pi as named harnesses. Its prose and round 1's secondary table disagree on pass rates: the primary sentence groups Pi with Codex CLI and ZCode at 61.9%, while mer.vin gives Pi 57.7%. The frontierharness.org dashboard carries no data in static HTML. The Databricks primary post gives no per-task dollar figure for Pi in its text, so AgentConn's "$0.74 per task via Pi" cannot be verified. Most of the other aggregators in the brief were not fetched within this pass's budget (see Gaps).

### Cited Findings
- Runta primary, [Introducing FrontierHarness Eval v1.1](https://runta.com/blog/introducing-frontierharness-eval-v1-1/) (published 2026-11-17, byline Shilin Zhu; WebFetch stored copy 2026-12-21 22:02 UTC):
  - 27,280 runs = 22 harness configurations x 5 models x 62 tasks x 4 attempts (248 trials per harness-model cell; my arithmetic). Text names 18 harnesses: Codex CLI, Pi, ZCode, Oh My Pi, Alma, OpenCode v1, OpenCode v2, Cline CLI, DeepSeek Harness: Creator, mini-SWE-agent, Antigravity CLI, and others.
  - "Exact version strings: none in the text" (WebFetch note). A Pi link points to tag v1.4.0 for Pi's default prompt, but the text does not say that version was tested. Round 1's "Pi 1.4.0" and "Oh My Pi 18.12.6" are therefore secondary-only.
  - Models, all served by Baseten: GLM-5.3, GLM-5.3-Flash, DeepSeek-V4.1-Flash-1017, Muse Spark Open, Kimi-K3.
  - Verbatim per extraction: "OpenCode v2 (lowest cost per task, $0.561), Pi, Codex CLI and ZCode (highest pass rate, 61.9%)." Also: "The harness with the highest pass rate was 5th to 20th of 22 in cost per task."
  - Best value per model (rule: lowest cost per pass, unless a rival costs up to 30% more per pass and passes at least 5 points more often): GLM-5.3 Codex CLI ($0.803 per pass); GLM Flash Pi; DeepSeek ZCode; Muse Oh My Pi; Kimi-K3 Alma. For Kimi-K3 the post notes Oh My Pi had the lowest cost per pass, and the rule picks Alma (9% more per pass, 6.5 points higher pass rate).
  - Oh My Pi: "Included, under the name 'Oh My Pi' (the page never uses 'OMP')." Exact version not stated.
  - Method: harnesses at defaults with maximum reasoning effort; costs estimated from list prices; 216 trials flagged for reward hacking and scored 0 (163 of them web lookups); built in partnership with Baseten, which served the models; Runta publishes the benchmark and supplies the runtime, with a fresh runtime per trial run through Harbor. The extraction found no sentence containing "independen", "sponsor" or "conflict". The mer.vin claim that the article calls the eval non-independent is not confirmed here.
  - Harbor Hub (https://hub.harborframework.com/): the post says ten jobs are stored there; whether they are public is not stated.
- Conflict, unresolved. Round 1's secondary table ([mer.vin](https://mer.vin/news/frontierharness-eval-v1-1-the-best-coding-agent-harness-per-model/?amp=1)) gives Pi 57.7% (716/1240) and OMP 57.3% (711/1240), with ZCode 61.9% and Codex CLI 61.1% at the top. The primary sentence above puts Pi with ZCode and Codex CLI at 61.9%. The mer.vin Pi count is internally consistent (716/1240 = 57.7%). The primary sentence matches mer.vin on ZCode but not on Codex (61.9% vs 61.1%). Do not quote Pi's 61.9% until the per-harness data is seen.
- frontierharness.org ([WebFetch, 2026-12-22 09:43 UTC](https://frontierharness.org/)): "The leaderboard and its charts need JavaScript." No harness rows, pass rates or costs in static HTML; no CSV or JSON links. Static text names Claude Code, Codex CLI and OpenCode, and not Pi or OMP. Links: leaderboard, arena, /live/ results, /about/ scoring page, sponsor and participation pages, two blog posts, and a GitHub repo.
- Databricks primary, [Benchmarking Coding Agents on Databricks' Multi-Million Line Codebase](https://databricks.com/blog/benchmarking-coding-agents-databricks-multi-million-line-codebase) (published 2026-07-08 per extraction; metadata shows a 2026-11-23 edit; authors Vinay Gaba, Ankit Mathur, Rishabh Singh, Patrick Wendell, Matei Zaharia; WebFetch stored copy 2026-12-17 10:06 UTC):
  - Prose figures: GLM 5.2 $1.28 per task, "statistically tied with Opus 4.8 on quality"; Opus 4.8 $1.94 per task, 87% completion; Sonnet 5 $2.09 per task, 81% completion. The text does not say which harness produced these.
  - Pi: "Pi sent about 3x less context per turn." Same model and thinking effort: "the cost per task differed significantly (more than 2x in some cases), while quality remained the same." "simple harnesses like Pi performed best on our workloads." Native comparison is "Claude Code/Codex" (model not named).
  - No Pi dollar-per-task or time-per-task figure appears in the text. Per-harness figures are in charts (Figure 1 and harness charts), which WebFetch cannot read. Task count not stated. Tasks are merged Databricks PRs rewritten as problems and graded by held-out tests, with no LLM judge (verbatim per extraction). OMP is not mentioned.
- Secondary headlines, not checked against the chart values (from search results only; not read): tech-insider, "GLM 5.2 Beats Opus 4.8 by 34% in Databricks Test" (https://tech-insider.org/databricks-coding-agent-benchmark-2026/); digg, "Pi Harness Matches Vendor AI Coding Agents at Half the Cost" (https://digg.com/tech/cckyqn0z).
- AgentConn's Databricks line, as carried in round 1 (community_benchmarks.md, T5): "$0.74/task via Pi vs $1.94/task native" is UNVERIFIED. The $1.94 Opus figure is in the Databricks prose without a harness label. The $0.74 figure is absent from the extracted prose.
- Not checked this pass (the brief's items): Harness-Bench (AgentConn describes it as GPT-5.3-Codex and Claude Opus 4.6, 5,194 trajectories, 106 tasks; this may be a different source from arXiv 2605.27922 in round 1, which lists no Pi); Composio "8 Best AI Agent Harnesses in 2026" (https://composio.dev/content/best-ai-agent-harnesses); Composio "Pi Agent vs OpenAI Codex" (https://composio.dev/blog/pi-agent-vs-codex); imec harness-cost blog (https://aistack.imec-int.com/blog/harness-cost); openbench (https://github.com/minghinmatthewlam/openbench); Codesota, llm-stats, benchlm, SWE-rebench, Kilo and OpenRouter usage; LMArena Code Arena (the Arena agent-code page is covered in KQ5).

### Inferences
- Both FrontierHarness texts agree that OMP is included and that Muse is OMP's best-value model. Muse's cost per pass is lowest for OMP in mer.vin's table ($1.212), which fits the primary rule. The disagreement is only about pass rates, especially Pi's.
- The Databricks prose supports "Pi is cheaper per task at equal quality for the same model in some cases." It gives no magnitude, so the $0.74 figure is plausible but unverified.

### Gaps
- FrontierHarness per-harness data: the dashboard is JavaScript-only, and the primary post's tables (Table 2 version table, Figures 1 and 3) are JavaScript-driven, so they could not be read. The v1.0 post (https://runta.com/blog/introducing-frontierharness-eval/) was not read.
- Databricks chart values are not readable through WebFetch.
- The aggregators named in the brief (Codesota, llm-stats, benchlm, SWE-rebench, Kilo/OpenRouter usage, Composio listicles, imec, openbench, Harness-Bench primary) were not checked.

## KQ5. Other boards found along the way

### Takeaway
Two more sources were checked and neither adds an OMP or Pi score. Arena's public agent-code leaderboard ranks models, not harnesses: it has no Pi, OMP, Claude Code or Codex rows. The February 2026 Terminal-Bench 2.0 analysis (KQ2) shows no visible Pi label. Several further leads came up in search and were not opened.

### Cited Findings
- Arena agent-code leaderboard ([pareto view](https://arena.ai/leaderboard/agent/code/pareto); [rankBy=labs view](https://arena.ai/leaderboard/agent/code?rankBy=labs); WebFetch 2026-12-22). Rows are models with an effort label, for example "Claude Fable 5.2 (Max)". The "Coding Index" top rows: Claude Fable 5.2 (Max) 1,492 (cost P50 $22.78 per task, 47 min); GPT-6.3 Astra (Max) 1,428 ($8.09, 20.3 min); Claude Opus 5.5 (Max) 1,422 ($15.56, 37.7 min). No harness column. No Pi, OMP, Claude Code or Codex row; the only substring matches were "Arena API" and "Compare". The banner says the scores come from "millions of real Agent Mode sessions" and links a methodology post (https://arena.ai/blog/agent-arena-methodology/, not fetched). No date. The HF changelog's "Arena ballot" (58 harnesses, v0.1.19) suggests a harness-level ballot exists that is not on this public page. That is unverified.
- Leads from search, not opened: openbench (https://github.com/minghinmatthewlam/openbench); redhat-et/coding_agent_bench (https://github.com/redhat-et/coding_agent_bench); MindStudio "Harness Arena" (https://www.mindstudio.ai/blog/harness-arena-agent-coding-benchmark/ and https://www.mindstudio.ai/blog/harness-arena-run-own-benchmark/); Epoch AI Terminal-Bench hub (https://epoch.ai/benchmarks/terminalbench) and FrontierSWE (https://epoch.ai/benchmarks/frontierswe); Vals archived Terminal-Bench 2.1 (https://www.vals.ai/benchmarks/terminal-bench-2-1); Snorkel Terminal-Bench 2.0 blog (https://www.snorkel.ai/blog/terminal-bench-2-0/); FrontierHarness npm package (https://socket.dev/npm/package/@frontierharness/eval); The New Stack harness-cost article (https://thenewstack.io/coding-agent-harness-costs/); dev.to "harness leaderboards are the new model leaderboards" (https://dev.to/max_quimby/harness-leaderboards-are-the-new-model-leaderboards-2omm).
- Pi version strings differ by board, so Pi configurations are not interchangeable across boards: Vals Pi 1.5.0 (round 1); HF board Pi 1.9.1 (pi19) and Pi 1.2.0 base (oppi-v2, Oppi); FrontierHarness Pi 1.4.0 (secondary only).

### Inferences
- Arena's public agent-code page does not rank harnesses, so it is unlikely to carry Pi or OMP as entries.

### Gaps
- Not checked: openbench, Epoch hubs, Vals TB 2.1 archive, MindStudio, Codesota, llm-stats, benchlm, SWE-rebench, OpenRouter and Kilo usage.
- The "Arena ballot" in the HF changelog is not visible on any page checked here.
