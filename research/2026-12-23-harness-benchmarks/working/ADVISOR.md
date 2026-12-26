# ADVISOR: review of the discovery plan (2026-12-22)

Legend: **[opened]** = I fetched it and it names two or more agents, or its abstract says so. **[seen]** = title or description only, in an API or search listing. **[guess]** = unverified. I did not audit any numbers.

## 1. Wrong assumptions and scope problems

1. **The skill file caps discovery.** `skill/researcher.md` says "avoid exceeding 15" tool calls and to stop there. `common.md` does not override it. Any lane that stopped near 15 calls stopped too early: check call counts, and add "ignore the 15-call limit" to every later prompt.
2. **The long tail is far bigger than "beyond 25-odd".** GitHub repository search returns `total_count` 186 for `"harness benchmark"` and 98 for `harness benchmark codex`. Many are empty tools. One D4 lane cannot cover HN, blogs, YouTube and GitHub. **Add lane D8, GitHub only.**
3. **"Compares two or more agents" needs a tier field**, or the report becomes unreadable. Suggested:
   - A: same model, different harness
   - B: agent+model pairs, confounded
   - C: observational (GitHub PR studies)
   - D: overhead only (tokens, memory, start-up)
   - E: tool with no published results. List separately; do not count.
   - F: component ablation inside one harness. Mark "scope unclear".
4. **OpenClaw/Hermes-type general agents are not addressed.** Include them when the tasks are coding (Claw-SWE-Bench); otherwise use a short "adjacent" list.
5. **Known boards were checked only for Pi/OMP.** SWE-rebench, Harness-Bench, SWE-bench, Multi-SWE-bench, SWE-PolyBench and Exgentic still need their harness lists. MERGE must not drop them as "known".
6. **Shared rate limits.** All lanes use one IP. arXiv returned 429 "Rate exceeded" to me. Stagger any reruns, and use the Hugging Face papers API or OpenAlex as fallback.

## 2. Places the lanes miss

### Lists to mine first (highest yield)
- **[opened]** `https://raw.githubusercontent.com/zeredy879/awesome-agent-harness-benchmarks/main/data/catalog.json`: 115 entries, 11 in category `direct`. -> D8
- **[opened]** `https://raw.githubusercontent.com/ai-boost/awesome-harness-engineering/main/README.md`: grep "bench". -> D8
- **[seen]** `ktwu01/benchmark-radar` (claims 62,500+ AI benchmarks tracked), `RyanAlberts/best-of-Agent-Harnesses`. -> D8
- **[opened]** `https://huggingface.co/api/papers/search?q=coding+agent+harness`: works without login. -> D2

### Boards and arenas -> D1
- **[opened]** sigmabench.com; prarena.ai; voratiq.com ("665 runs · 26 agents"); insights.logicstar.ai ("Agents in the Wild"); skillsbench.ai (27 agent–model configurations); nextjs.org/evals; swe-arena-swe-agent-arena.hf.space; homm3arena.com/report; swtbench.com
- **[opened, content needs a browser]** dpaia.dev (JetBrains Developer Productivity AI Arena), liveswebench.ai, index.openhands.dev
- **[opened, harness comparison not confirmed]** gosuevals.com ("Each model-agent combination undergoes 5 runs"), stet.sh, programbench.com, codeclash.ai, HF Space `red-hat-emerging-technologies/coding-agent-leaderboard`
- **[seen]** Harness Arena (`Ondemand-OSS/harness-arena`, blind pairwise); Hugging Face dataset `harborframework/terminal-bench-2-leaderboard` (submissions)
- designarena.ai now redirects to intelligence.ai. Its agent arena (`?arena=agents`) needs a capture.

### Papers -> D2
Abstract read, compares harnesses:
- 2607.22585 Scaffold Effect (Goose, OpenCode, OpenHands-SDK)
- 2610.04433 What Does a Harness Buy? (Claude Code, mini-SWE-agent, OpenCode; seven models)
- 2612.02442 Freehand (against Codex, Claude Code, Gemini CLI)
- 2608.08654 MCP vs CLI (seven scaffoldings, five models)
- 2611.41619 Model or Scaffold?
- 2609.17394 Coding Agents Have Converged
- 2606.12344 Claw-SWE-Bench
- 2612.02506 MergeReady-Bench (Claude Code, Codex)
- 2611.14952 JoyFrontBench (OpenHands, OpenCode)
- 2612.13254 Spec2Repo (two scaffolds)
- 2611.20882 Accelerate Bench (16 model+harness agents)
- 2605.27922 Harness-Bench paper

Tier F: 2608.26218 (two configurations of one harness), 2609.20804.
**[seen]**: 2607.20911 WorkBuddy Bench, 2608.00267 LoopsBench, 2612.33685.

### Security, quality and PR studies -> D7
- **[opened]** 2610.07639 HarnessSecurity-Bench (2,500 trials, GLM-5.2 fixed); 2611.27112 Markdown Is Not a Firewall (four CLIs); 2607.13085 pentesting (Codex, OpenCode, Pi)
- **[opened]** AIDev family: 2602.08915, 2609.17598, 2612.17282. arXiv `abs:AIDev AND abs:"pull requests"` returned 40 papers, my result cap. Treat AIDev as **one dataset with many papers**, not 40 benchmarks. Datasets: `hao-li/AIDev`, `hao-li/AIDev-7.6M`.
- **[opened]** endorlabs.com/research/ai-code-security-benchmark (200 tasks); greptile.com/benchmarks and aimultiple.com/ai-code-review-tools (review bots)
- Martian codereview.withmartian.com: loads, but needs a browser.

### Vendors -> D3
- **[opened]** surgehq.ai/blog/benchmarking-coding-agent-harnesses; octomind.run/blog/coding-agent-benchmark-real-prs; testdino.com/blog/harness-overhead-benchmark (11 agents); aictrl.dev/blog/headless-coding-agent-cli-benchmark; aimultiple.com/agentic-cli and /ai-coding-benchmark; render.com/blog/ai-coding-agents-benchmark; endorlabs.com/learn/claude-fable-5-take-two-same-model-different-harness-and-a-very-different-result; huggingface.co/blog/ibm-research/cuga-harness (general agents)
- **[opened, mostly model-focused]** databricks.com/blog/one-attempt-isnt-enough-letting-coding-agents-try-again-changes-leaderboard
- **[blocked, 403]** snowflake.com/en/blog/engineering/Benchmarking-coding-agents/: needs a capture
- benchgen.com/blog: at least partly re-reports others' data (Artificial Analysis, Harness-Bench). Trace it; do not count it as a new test.

### Community -> D4
- **[opened]** fariszr.com/benchmarks (HarnessMark: four harnesses, six models, 560 trials); systima.ai/blog/claude-code-vs-opencode-token-overhead; grigio.github.io/ship-harness-bench; alvins82.github.io/hangar-harness-model-tests; thoughts.jock.pl/p/ai-coding-harness-agents-2026 (may be opinion)
- **[seen]** four or more grigio.org harness posts; mattwigdahl.substack.com; danieltenner.com small test; future-os-blog.github.io (compaction); `promptdriven/pdd` research folder (Pi vs DeepSeek Harness)

### GitHub repositories -> D8
- **[opened]** `reacher-z/HarnessBench` (everyday online tasks), `fl4p/harness-benchmarks`, `roboco-io/coding-agent-benchmark`, `adeotek/coding-agent-bench`, `ribauderie/HarnessAnalysis`, `123123213weqw/xharness-bench`. `microsoft/FreeHand` belongs with its paper.
- **[seen]** `Muvon/octobench` (possibly the Octomind source), `boundary-bench/boundary-bench`, `minghinmatthewlam/openbench` (maybe the known OpenBench: check), `rajshah4/harness-benchmark`, `tufantunc/harness-benchmark`, `linkalls/opencode-codex-harness-bench`, `AmirinNS/harness-bench`, `BlaidddDrwg/harness-bench`, `wondelai/ai-coding-harness-benchmarks`, `raphaeldelors-code/harnessbench`, `nyosegawa/harness-bench`
- Method: run `gh search repos` with short queries (two to four words; long ones returned nothing), sorted by both stars and updated. Read each README and results folder. Put repositories without results in tier E.

### Social and non-English -> D5, D6
- Working when I tried them: `https://api.bsky.app/xrpc/app.bsky.feed.searchPosts` (the `public.api` host returned 403), `https://lobste.rs/t/ai.json`, `https://lemmy.world/api/v3/search`, Qiita, Zenn, GeekNews, sov2ex.
- Failing: Reddit JSON 403; Arctic Shift 500 "Technical difficulties"; PullPush no response. Retry the last two later; use captures for Reddit.
- The awesome list has zh-CN, ja and ko READMEs. `narwhrl/harness-evals` is partly in Chinese.
- **[guess]** Chinese vendors may publish comparisons only on WeChat or Zhihu; try captures.

## 3. Extra capture queries (number from q40)

- q40 "same model" "different harness" results
- q41 harness benchmark opencode pi codex "pass rate"
- q42 coding agent token overhead comparison claude code opencode codex
- q43 AI code review benchmark coderabbit greptile copilot cursor bugbot
- q44 coding agent pull request acceptance rate codex devin copilot cursor
- q45 junie vs claude code benchmark
- q46 droid vs codex vs claude code terminal-bench
- q47 github copilot cli vs claude code benchmark
- q48 antigravity cli vs claude code vs codex benchmark
- q49 deepseek harness vs claude code vs opencode benchmark
- q50 devin vs jules vs codex cloud vs cursor agent tested
- q51 local model coding harness benchmark qwen opencode pi
- q52 prompt injection benchmark claude code codex gemini cli
- q53 site:github.com harness-bench results claude code codex opencode
- q54 site:substack.com coding agents benchmark tested
- q55 智能体 harness 评测 同一模型 对比
- q56 ハーネス 比較 同じモデル Claude Code OpenCode Codex
- q57 하네스 벤치마크 Claude Code OpenCode 비교

Pages to capture: dpaia.dev, liveswebench.ai, index.openhands.dev, sigmabench.com, intelligence.ai (`?arena=agents&harness=standard`), codereview.withmartian.com, arena.ai/leaderboard (403 to curl), the Snowflake post.

## 4. Lane routing

Lanes are already running, so do not interrupt them. After they end, `grep` each item above against all `d*.md`. Send only the misses to one gap lane (**D9**), and launch **D8** as soon as a slot is free. Late captures also need an owner: give them to D9.

## 5. Risks for verify and report

1. **Name collisions.** At least seven unrelated projects are called "harness-bench" or "HarnessBench". Key every entry on URL plus owner, never on name.
2. **Double counting.** Watch for vendor posts with a paper and a repository (Freehand; perhaps Octomind), Terminal-Bench submissions repeated in vendor posts, Artificial Analysis re-reports, and the AIDev papers.
3. **Keyword hits are not comparisons.** Agent names appear in navigation, adverts and page scripts. VERIFY must quote a results line with two agents, not a mention.
4. **Self-interest.** Many publishers sell a contestant (Octomind, Freehand, Impulse). Add a "publisher sells a contestant: yes/no" field.
5. **Script-rendered boards.** An empty curl result is not absence. Look for the JSON endpoint or a capture before writing "no harness column".
6. **Moving boards.** Record version and read date. Never merge Terminal-Bench versions, or different efforts, into one ranking.
7. **Dates and search summaries.** HN submission dates are not publication dates. Google's "AI Overview" text in captures is not a source.
8. **Verify load.** Verify tiers A and B fully. For C to F, check the URL, the agents named, the size and one headline line. Split chunks by source type so arXiv calls sit in one lane.
9. **Report shape.** Lead with a count by tier, then one table per tier. State the search limits (Reddit, X, WeChat) plainly: "every benchmark" cannot be proven, only "all found by these routes".
