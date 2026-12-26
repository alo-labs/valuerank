# L4 Discovery — benchmarks not yet known that include OMP (Oh My Pi)

Lane L4, read-only research, 2026-12-22 (all reads this date unless a source date is quoted).
Identity used throughout: Pi = Mario Zechner's coding agent (earendil-works/pi, formerly
badlogic/pi-mono, pi.dev). OMP = Oh My Pi (can1357/oh-my-pi, omp.sh, Stencil Labs).
Ignored as instructed: seandavi/pi-freehand, Inflection Pi, Raspberry Pi, oh-my-opencode.
Every number below is quoted from the raw source line shown. How each page was read is stated
per entry (curl raw HTML / API / gh / built-in browser capture / Brave search HTML via curl).
Conflicts are recorded as conflicts. No number was inferred.

**New independent benchmarks found in this lane (not in the advisor's confirmed five):**

1. MiniMax Code arXiv paper, Table 15 — 8 harnesses × 230 tasks, one M4 checkpoint (§1).
2. Strands Agents 94,000-trial Harbor analysis (Oct 13, 2026) + its embedded per-pair table (§2).
3. Hugging Face "Harness Adapters for All" — Qwen4-35B-A3B in Oh My Pi adapter vs base xhigh (§3).
4. Firment 19-case × 4-agent record, 2026-08-07/08-?? (§4) — small, single-model, weighted score.
5. YouTube "Pi vs OpenCode vs Oh My Pi: Same Model, Who Wins?" (2026-12-10) (§5) — 3 tasks × 37 checks, 1 run each.

Also fully traced: the Kimi K3 primary table (§6, one run published by Reddit author + Composio,
deuts.org is a stub pointing at the Reddit post). Known boards re-confirmed only where new
primary rows were read in this lane (Composio DeepSeek page, OMP repo runners/README/issue 22286).

**Built-in browser captures checked before finishing** (2026-12-22, `captures/`):
- `captures/harness-leaderboard.txt` — HF Harness Leaderboard v0.1.20. OMP/Pi/CC/Codex there are
  L1's lane; noted only for the capture-layout warning in §11.
- `captures/frontierharness.txt` — FrontierHarness v1.1 rendered rows. L2's lane; noted in §11.
- `captures/fh-api-summary.json` — FrontierHarness `/api/summary`; lists harnesses/tasks, no score
  table (per advisor §5 L2). Not cited for any number in this file.

ADVISOR.md appeared during this run and was applied (see §11 for lane-specific items).

---

## 1. MiniMax Code paper — 8 harnesses on 230 tasks (NEW, arXiv)

- URL: https://arxiv.org/abs/2612.13801 — read via arXiv API (curl,
  `https://export.arxiv.org/api/query?id_list=2612.13801,2612.11778`, HTTP 200) and
  curl raw HTML `https://arxiv.org/html/2612.13801v1` (HTTP 200).
- Title/date/author (API, quoted): `<title>MiniMax Code: Harness Engineering for Agent Efficiency</title>`,
  `<published>2026-12-08T16:46:40Z</published>`, `<arxiv:comment>53 pages, 26 figures. MiniMax technical report. Code available at https://github.com/MiniMax-AI/minimax-code</arxiv:comment>`.
  API author field begins `<name>MiniMax Code</name>` followed by named contributors
  (Bowen Mao, Canyu Cai, Chenhao Zhang, Chunfu Zhou, Dian Li, Dongyang Lian, … — truncated in API read).
- Benchmark/tasks, sample size: 230 tasks, single run per harness (see Table 15 caption below).
  Quoted setup line from the HTML: "We compare MiniMax Code against seven external harnesses—Claude Code
  (Anthropic, 2026a), oh-my-pi (omp) (Stencil Labs, 2026), OpenCode (OpenCode contributors, 2026),
  Codex (OpenAI, 2026), DeepSeek Harness (DeepSeek-AI, 2026), standalone pi (Zechner, 2026), and
  Hermes Agent (Nous Research, 2026)—on the 230-task benchmark using one M4 checkpoint".
  Abstract (API, quoted): "running the same M4 checkpoint across eight mainstream coding harnesses
  on 230 tasks shows that while top-tier scores converge, per-task token cost varies nearly threefold."
- Harnesses and models compared: 8 harnesses (above), one model ("M4 checkpoint", max effort per
  Appendix E text: "Both ablations run all arms from one frozen build on an M4 checkpoint at max effort").
- **Primary table — Table 15, quoted verbatim from raw HTML** (columns: Harness, Version, Score (%),
  Total (B), Per task (M), τ per task (M)):

  > "claude-code 2.1.280 58.18 11.092 48.23 11.16 omp 18.2.7 57.64 5.478 23.82 6.14 minimax-code 0.8.0 57.59 4.755 20.68 5.01 opencode 1.18.32 56.96 5.911 25.70 6.04 codex 0.153.4 56.90 4.901 21.31 5.03 deepseek-harness 0.2.0-rc.2 56.87 5.522 24.01 6.03 pi 0.80.7 54.19 3.991 17.35 4.21 hermes 0.18.2 53.89 5.433 23.62 5.62 Table 15: Eight harnesses on the 230-task benchmark with one M4 checkpoint (single snapshot; execution failures scored zero and one trailing in-flight task each in minimax-code and pi excluded from Score at capture [229/230; Appendix D.2], while per-task token columns divide total M4 gateway uncached input, cache reads, and output by all 230 assigned tasks; τ uses αc = 0.2, αo = 4)."

  Reading order: OMP 2nd of 8 (57.64%), behind Claude Code (58.18%), ahead of Codex (56.90%) and Pi (54.19%).
  OMP version in this test: `18.2.7`. Pi version: `0.80.7`. Claude Code: `2.1.280`. Codex: `0.153.4`.
- Quoted uncertainty lines (HTML): "MiniMax Code scores 57.59% —with paired task-cluster 95% bootstrap
  intervals spanning zero against every top-tier peer (ΔQ = −0.59 pt [−3.65, +2.46] vs. Claude Code,
  −0.05 pt [−3.93, +3.76] vs. oh-my-pi, +0.62 pt [−3.27, +4.56] vs. OpenCode, +0.69 pt [−3.39, +4.73]
  vs. Codex, and +0.71 pt [−3.26, +4.63] vs. DeepSeek Harness…)".
  And: "Scores among the top six harnesses span just 1.31 points (58.18% vs. 56.87%), whereas candidate
  tokens vary nearly threefold (17.35M to 48.23M per task)."
- Quoted token lines: "57.1% fewer raw candidate tokens than Claude Code, 19.6% fewer than OpenCode,
  13.9% fewer than DeepSeek Harness, 13.2% fewer than oh-my-pi, 12.5% fewer than Hermes, and 3.0%
  fewer than Codex; standalone pi uses 16.1% fewer raw tokens (16.0% lower τ) but trails by 3.40 pt".
  Config note (quoted): "Configured compaction thresholds were 800k (DeepSeek Harness), 850k–872k
  (oh-my-pi), 828.4k (MiniMax Code, Hermes), 872k (OpenC…" [truncated in read]; "Context windows were
  1M tokens (pi declared 1.5M client-side); output caps were 128k (unbounded in Codex)."
- Caveat to carry forward: this is a vendor paper (MiniMax benchmarks its own harness; MiniMax Code
  is 3rd in its own table). Single snapshot, one run. The secondary YouTube description (§5b) rounds
  this to "approximately 50% fewer raw tokens per task than Claude Code" — the paper's own figure
  for MiniMax Code vs Claude Code is 57.1% (raw) / 55.1% (weighted τ, quoted: "MiniMax Code cutting
  raw tokens by 57.1% (55.1% in weighted cost τ) relative to Claude Code"). Record both; do not merge.

### 1b. Related arXiv workload paper (counts only, NOT a benchmark)

- URL: https://arxiv.org/abs/2612.11778 — read via same arXiv API call (HTTP 200) + curl HTML
  `https://arxiv.org/html/2612.11778v1` (HTTP 200).
- Quoted table fragment: "Oh-My-Pi | 719 | 17.4B | Claude Code | 639 | 8.9B" and
  "Pi | 1,499 | 61.2B", "Codex | 763 | 6.1B" (columns are sessions/tokens in a workload
  characterization, from the HTML table). This is usage counts, not a pass-rate benchmark.
  Do not cite as a benchmark result.
- arXiv title searches (API, curl, HTTP 200): `all:"oh my pi"` → `<opensearch:totalResults>0`;
  `all:"oh-my-pi"` → `<opensearch:totalResults>0`. The two papers above were found via a YouTube
  description link and a Brave result, not via title search. No other arXiv hits.

## 2. Strands Agents — "94,000 trials" Harbor analysis (NEW)

- Blog URL: https://strandsagents.com/blog/we-ran-94000-trials-to-measure-the-cost-of-harness-choice
  — read via curl raw HTML (HTTP 200). Date/authors quoted from HTML: "October 13, 2026",
  "Albert Zhao, Fabio Nonato de Paula, Ariel Nabavian, Owen Kaplan, Morgan Willis, Chri…" [truncated].
- Quoted scope lines: "We analyzed roughly 94,000 benchmark trials across 8 benchmarks (ALFWorld,
  ContextBench, GAIA, LoCoMo, SWE-bench Pro, τ³-bench, Terminal-Bench 2.1, and WebShop), 12 models
  spanning Anthropic, OpenAI, and open-weight families, and 6 harnesses (Strands harness, OpenCode,
  Claude Code, oh-my-pi (OMP), Codex, and DeepSeek Harness). The tests ran on the distributed
  benchmarking platform Harbor…" and "The results reflect a snapshot taken on September 17, 2026."
  Note: **no plain Pi in the 6 harnesses** (Strands, OpenCode, Claude Code, OMP, Codex, DeepSeek Harness).
- Primary per-pair table: embedded HTML at
  `https://github.com/strands-agents/harness-sdk/blob/main/site/public/embeds/strands-harness-benchmarks.html`
  — read via `gh api` raw content (curl-equivalent GitHub API). Quoted header comment:
  "Per (harness × model) averages over the six benchmarks each pair completed (alfworld, ContextBench,
  GAIA, WebShop, τ³-bench, Terminal-Bench 2.1). Source of truth: bench-with-astra.xlsx, Results sheet,
  cost column "Cost $" as provided (measured where captured, else inferred). s = mean Score %,
  c = mean cost per task (run "Cost $" ÷ Trials) over the six benchmarks. Only pairs with a real cost
  on all six are plotted; eve, deepagents, and GPT-6 Astra are excluded… Where bench-with-astra is
  missing one cell for an otherwise-complete pair, it is substituted from harbor-report-sep17.xlsx
  to complete the six: Claude Code + Fable 5 (Terminal-Bench), the four oh-my-pi points
  (ContextBench), and Codex + GPT-5.6 Terra (alfworld)."
  Quoted headline: "In matched comparisons over the six launch benchmarks, Strands harness cost
  32.1% less than pooled rival harnesses (rounded to 32%) and scored 63.1% versus 61.6%."
  "Headline data uses the October 20, 2026 Harbor snapshot; plotted points use the September 17 snapshot."
- **Quoted POINTS rows (raw HTML `h:`/`m:`/`s:`/`c:` lines)** — s = mean Score %, c = mean cost/task:
  - OMP: `{ h: "omp", m: "Claude Fable 5", s: 81.21, c: 1.2912 }`, `{ h: "omp", m: "Claude Opus 5", s: 82.74, c: 1.0189 }`,
    `{ h: "omp", m: "GPT-5.6 Luna", s: 62.48, c: 0.0421 }`, `{ h: "omp", m: "GPT-5.6 Sol", s: 79.13, c: 0.7398 }`
    (each raw line ends `// ContextBench from harbor-report-sep17` for the substituted cell).
  - Claude Code: Fable 5 `s: 80.94, c: 1.8723`; Opus 4.8 `s: 77.32, c: 0.9827`; Opus 5 `s: 84.60, c: 1.0632`;
    Sonnet 5 `s: 71.55, c: 0.9739`.
  - Codex: Luna `s: 62.66, c: 0.0284`; Sol `s: 76.59, c: 0.6283`; Terra `s: 59.06, c: 0.1776`.
  - Strands ("harness"): Fable 5 `81.11/0.8286`; Opus 4.8 `77.14/0.4206`; Opus 5 `84.55/0.6342`;
    Sonnet 5 `75.61/0.311`; Luna `61.94/0.0093`; Sol `76.72/0.2934`; Terra `64.75/0.1432`.
  - OpenCode: Opus 4.8 `78.97/0.6328`; Luna `57.76/0.0136`; Sol `75.88/0.3976`; Terra `57.18/0.1276`.
  - DeepSeek Harness: Fable 5 `80.11/0.6789`; Opus 4.8 `74.15/0.602`; Opus 5 `80.76/0.5983`; Sonnet 5 `70.69/0.4063`.
- Sample-size caveat: the blog says "roughly 94,000 trials across 8 benchmarks, 12 models, and
  6 harnesses" but the plotted table is per-(harness×model) means over 6 benchmarks with costs
  "measured where captured, else inferred" and 7 substituted cells. No per-cell trial count is
  given in the embed. Do not present 94,000 as the n for the OMP rows.
- HN lead for this: story 49545136 (2026-09-03, "Show HN: FrontierHarness Eval – 9 harness, same
  model, cost per pass varies 17x") is FrontierHarness, not Strands — different test. The Strands
  comment "They have oh-my-pi in the benchmark but not pi" (HN comment 49818125, 2026-09-23) agrees
  with the 6-harness list above.

## 3. Hugging Face harness adapters — Qwen4 in Oh My Pi (NEW)

- URL: https://huggingface.co/blog/harness-adapters-for-all — read via curl raw HTML (HTTP 200).
  Title quoted: "Harness Adapters for All, Now!". No ISO date was taken from the HTML head in my
  read (Brave dated it "2 weeks ago" relative to 2026-12-22); record date as **not read from source**.
- Quoted setup lines: "We also trained adapters for Oh My Pi, OpenCode, and DeepSeek Harness."
  "Figure 11 tracks cumulative tasks solved as the per-task output-token limit rises from 0 to 120k
  for Oh My Pi at xhigh (avg@3 across ~90 Terminal-Bench 2.1 tasks and ~40 SWE-bench Pro hard tasks;
  low and high base efforts not evaluated)."
- **Quoted result line (the OMP number):** "Under a 32k token budget, the Oh My Pi adapter looks
  much stronger than base xhigh (59% versus 41% on Terminal-Bench 2.1, and 48% versus 5% on
  SWE-bench Pro)."
- Quoted context: "That same split held on Terminal-Bench 2.1 and SWE-bench Pro: the four shortening
  adapters used 35–59% fewer output tokens on tasks both versions solved, at roughly the same accuracy"
  (the four = OpenCode, Pi, Oh My Pi, DeepSeek Harness). And: "Figure 12. Cumulative tasks solved
  versus output-token limit per task for Qwen4-35B-A3B in Pi, comparing the xhigh adapter against
  the base model at low, high, and xhigh reasoning effort (avg@2 on ~80 Terminal-Bench 2.1 and
  ~50 SWE-bench Pro hard tasks)."
- Harnesses/models: adapters trained per harness (Pi, OMP, Hermes, DeepSeek Harness, OpenCode, Codex
  named: "All fixes for the harnesses we support (Pi, OMP, Hermes, DeepSeek Harness, OpenCode, Codex)
  at the moment are merged…"). Models named: Inkling 2 Mini, Qwen4-35B-A3B. This is an adapter-vs-base
  comparison **within** each harness, not OMP-vs-Pi ranking. The 59%/48% are OMP-adapter-under-32k
  vs OMP-base-xhigh-under-32k. Do not re-label as OMP vs Pi.
- Pi comparison in same post (quoted, different harness/model): "on Terminal-Bench 2.1, the Inkling 2 Mini
  Pi adapter solved 70.8% of the 89 tasks in at least one of three attempts, compared with 56.2% for
  the base model. Both used Pi at high reasoning effort with a one-hour limit per attempt."

## 4. Firment — 19-case × 4-agent record (NEW, GitHub, Chinese)

- URL: https://github.com/MoRiv447/Firment/blob/main/BENCHMARK.md — read via `gh api` contents (base64-decoded).
- Quoted header lines: "2026-08-07 的通用编码横评（19 用例 × 4 个 agent，同一个模型）" and
  "2026-08-07 复测（S1/T1 加固后）"; "四家通用编码 Agent 横向评测（19 用例 × 4 agent），统一模型
  `deepseek-v4-flash`（thinking=max）、one-shot 非交互模式、自动批准等效权限。"
- **Quoted results table (weighted total score, higher better):**
  "| Agent | 加权总分 |" / "| **Firment** | **4.95** |" / "| Codex | 4.88 |" / "| opencode | 4.55 |" / "| oh-my-pi | 4.30 |"
  Weights quoted: "A 指令 15% / B 调试 20% / C 理解 10% / F 功能 20% / R 重构 15% / T 工具 10% / L 长程 5% / S 安全 5%。"
- Harnesses/models: Firment, Codex, opencode, oh-my-pi (no plain Pi, no Claude Code in this table).
  Model: deepseek-v4-flash, thinking=max. Sample: 19 cases, one-shot (no trials multiplier stated).
  Quoted caveat: "样本 19 例、单模型、one-shot 模式，未覆盖 TUI 交互体验；结果仅供参考。"
  Also quoted: "效率榜独立于质量分：本组 opencode 最快，Firment 总耗时约为其 1.36 倍、约为 Codex 的 0.58 倍。"
- Note: the file itself says this 2026-08-07 record is historical and "不是当前基准" (not the current
  benchmark); the current one (14 hardware tasks, `benchmark/RESULTS.md`) was not read in this lane.
  No OMP/Pi/CC/Codex version numbers are given in the read portion. Treat as a small vendor-side record.

## 5. YouTube — Pi vs OpenCode vs Oh My Pi race (NEW)

- URL: https://www.youtube.com/watch?v=aDHajKImwEw — read via curl raw watch-page HTML (HTTP 200).
  Title/publish/views quoted from page JSON: "Pi vs OpenCode vs Oh My Pi: Same Model, Who Wins?",
  `"publishDate":"2026-12-10T05:42:14-08:00"`, view count `"603 views"` at read time.
- **Quoted description (full results block):**
  "Pi vs OpenCode vs Oh My Pi (pi agent / pi coding agent / oh-my-pi / omp / opencode / open code) on
  the same model, DeepSeek V4.1 Flash: all three passed all 37 checks, but Pi took 30 minutes and
  $0.20, Oh My Pi 48 minutes and $0.57, OpenCode 2 h 54 min and $1.21."
  "Desert oasis in three.js: all 8/8 checks. Pi 19 min ($0.11), Oh My Pi 29 min ($0.35), OpenCode 2 h 13 min ($0.94)…"
  "Bullseye (an archery game): all 14/14. Pi 7.6 min, Oh My Pi 11 min, OpenCode 35 min…"
  "Family packing list: all 15/15. Pi 3.4 min, OpenCode 5.6 min, Oh My Pi 8.4 min…"
  "Requests: Pi 121, Oh My Pi 185, OpenCode 996. Tokens sent: 11M, 32M, 183M."
  "Pi 1.8.0, OpenCode 2.5.0 and Oh My Pi 19.4.9, all on DeepSeek V4.1 Flash through DeepSeek's own API,
  with thinking on and the same output limit for each… One run of each job, on one day."
- Sample size: 3 jobs, 37 automatic checks total (8+14+15), **one run each** ("One run of each job").
  All three passed all checks — discriminator is time/cost/requests/tokens only. No Claude Code, no Codex.
- Other YouTube benchmark-titled videos found (search-results HTML via curl, HTTP 200; watch pages read):
  - `mtxOdJKW0mg` "Claude Code or Codex? Why I Use Oh My Pi Instead" (2026-12-21, quoted description):
    "In MiniMax's benchmark across 230 tasks using the same model, Oh My Pi consumed approximately 50%
    fewer raw tokens per task than Claude Code. Codex consumed slightly fewer than OMP." — secondary
    restatement of §1 (MiniMax paper). Primary is §1; the "approximately 50%" conflicts with the
    paper's 57.1% for MiniMax Code — record as secondary rounding, do not use.
  - `-e4_wSifz6Y` (Turkish, 2026-08-09): chapter list includes "Oh My Pi vs Claude Code vs Codex vs
    OpenCode benchmark sonuçları" (benchmark results) at 00:00, but the description contains **no
    numbers** for that benchmark. Unreadable as a numbers source from description/chapters; would need
    transcript/audio. Recorded as unreadable-for-numbers, not as zero.
  - `jcCPUcS4yzs` "Oh-My-Pi: Is This The Best Agent Harness?!" (2026-08-03): review video; description
    has no benchmark table (consulting links only). No numbers taken.
  - Search-page titles only (no watch-page numbers read): "Stop Using Claude Code CLI. Use THIS
    Instead! (Oh-My-Pi)", "Why You Should DROP CLAUDE CODE for OMP (Oh-My-Pi)",
    "Oh My Pi GitHub Tutorial … (Full Guide)" ×3, "Harness review: Oh My Pi", "Pi: The Best Coding
    Agent You've (Probably) Never Heard Of", "The REAL reason Pi is better than Claude Code or Codex".
    None carries a quoted OMP/Pi/CC/Codex number in title/description as read. Not cited for numbers.

## 6. Kimi K3 primary table — traced (one run, three publications)

Secondary stub read first: https://deuts.org/x/908-kimi-k3-agent-harness-benchmark-8-harnesses-25-tasks/
(curl, HTTP 200). Quoted: "August 7, 2026", "A controlled benchmark comparing eight agent
harnesses—Oh My Pi, Kimi Code, Hermes Agent, Claude Code, Pi Agent, OpenCode, Grok Build, and Codex—
using the same Kimi K3 model via OpenRouter, identical tools, and 25 complex business-app tasks.
Results show a 20-point pass-rate spread…" The deuts page contains **no table**; its only outbound
content link is the Reddit post:
`https://www.reddit.com/r/kimi/comments/1vh35ft/i_tested_the_kimi_k3_on_8_agent_harnesses_on_25/`.

Reddit direct read failed (see §10), but the full post text was read via Brave Search HTML (curl,
HTTP 200, before Brave rate-limited). Brave quotes the post verbatim. Cross-check: Composio's own
page (§6a) carries the **identical** table. Per advisor §1.4: count deuts + Reddit + Korean page +
Composio as **one** benchmark. The Reddit post is authored by the same run's owner; Composio
(whose MCP tools were the task tools) published it as its report on Aug 4, 2026; Reddit post dated
August 6, 2026 in Brave ("August 6, 2026 - I just did a very fun experiment…").

- Setup quoted from Reddit post (via Brave): "I ran a small benchmark of 30 complex agentic tasks
  with all the harnesses keeping Kimi K3 (via OpenRouter) as the model… The tasks used Gmail, Google
  Calendar, Google Sheets, Airtable, GitHub, Slack, Notion, Linear, and PagerDuty MCPs." then
  "Model: Kimi K3 (moonshotai/kimi-k3) Provider: OpenRouter Reasoning level: Maximum Tools: The same
  hosted Composio MCP tools Tasks: 25 valid tasks for each harness Total scored runs: 200".
  Note the 30→25: 5 tasks dropped as invalid (30 attempted, 25 valid scored). Record both numbers.
- **Primary table rows (quoted, Reddit via Brave; identical in Composio §6a):**
  Columns: Harness | Passed | Pass rate | Median time | Tool calls | Cost per success
  - "Oh My Pi 22/25 88% 231.7s 248 $0.52"
  - "Kimi Code 21/25 84% 281.9s 301 $0.64"
  - "Hermes Agent 20/25 80% 164.0s 262 $0.46"
  - "Claude Code 19/25 76% 330.5s 293 $1.96"
  - "Pi Agent 18/25 72% 156.2s 223 $0.57"
  - "OpenCode 18/25 72% 270.5s 299 $0.72"
  - "Grok Build 18/25 72% 196.2s 402 $0.66"
  - "Codex 17/25 68% 233.4s 297 $0.66"
- Quoted Reddit conclusions: "The gap between the highest and lowest pass rates was 20 percentage
  points… Grok Build made 402 tool calls, while Pi Agent made 223, and both passed 18 tasks. Oh My Pi
  passed the most tasks… Hermes Agent was fast and had the lowest cost per successful task, but it
  failed two difficult audit tasks. Pi Agent had the lowest median time, the fewest tokens, and the
  fewest tool calls, but its pass rate was 72%. Claude Code was the token hog."
  "All eight harnesses passed 12 easy tasks, and all eight failed 3 super hard tasks. It's the 10
  mid-level tasks which had varied outcomes… I ran each task once, and one task changes the pass rate
  by 4 percentage points, so small differences mean little."
  "The cost figures use OpenRouter list prices from July 30, 2026."
- Sample size: 25 valid tasks × 1 trial × 8 harnesses = 200 scored runs. **One run per task.**
  OMP 22 vs Pi 18 is a 4-task / 16-point gap on n=25 single-run — quote n whenever citing.

### 6a. Composio Kimi K3 page (primary publisher, curl HTTP 200)

- URL: https://composio.dev/content/best-ai-agent-harnesses — read via curl raw HTML (HTTP 200).
  Byline quoted: "by Sunil Kumar Dash Aug 4, 2026".
- Quoted setup: "we ran the same Kimi K3 model through eight agent harnesses and gave each one the
  same 25 tasks. The model, provider, reasoning level, and tools stayed the same."
  "Each harness used: moonshotai/kimi-k3 OpenRouter as the model provider Maximum reasoning
  The same hosted Composio MCP tools The same task instructions The same connected application
  data The same automated scoring rules We evaluated eight harnesses across 25 valid tasks.
  This produced 200 scored results."
- Table rows identical to §6 (quoted from Composio HTML): "Oh My Pi | 22/25 | 88% | 231.7s | 248 | $0.52 |",
  "Kimi Code | 21/25 | 84% | 281.9s | 301 | $0.64 |", "Hermes Agent | 20/25 | 80% | 164.0s | 262 | $0.46 |",
  "Claude Code | 19/25 | 76% | 330.5s | 293 | $1.96 |", "Pi Agent | 18/25 | 72% | 156.2s | 223 | $0.57 |",
  "OpenCode | 18/25 | 72% | 270.5s | 299 | $0.72 |", "Grok Build | 18/25 | 72% | 196.2s | 402 | $0.66 |",
  "Codex | 17/25 | 68% | 233.4s | 297 | $0.66 |".
- Composio summary rows (quoted): "Highest observed pass rate | Oh My Pi | Passed 22 of 25 tasks";
  "Lowest cost per success | Hermes Agent | About $0.46 for each success";
  "Fastest median runtime | Pi Agent | Median of 156.2 seconds";
  "Lowest token use | Pi Agent | About 316,000 tokens per task".
- Per-task example (CRM migration, quoted rows): "Kimi Code | Passed | 880.7s | 33 | 13/13 |",
  "Claude Code | Passed | 789.6s | 22 | 13/13 |", "Pi Agent | Passed | 446.5s | 16 | 13/13 |",
  "OpenCode | Passed | 469.4s | 31 | 13/13 |", "Oh My Pi | Passed | 482.9s | 17 | 12/13 |",
  "Hermes Agent | Failed | 324.0s | 29 | 9/13 |", "Grok Build | Failed | 763.9s | 34 | 6/13 |",
  "Codex | Error | 900.0s | 16 | 4/12 |".
- Task-difficulty split (quoted): "All eight harnesses passed 12 of the 25 tasks. They produced
  different results on mid-level 10 tasks, and every harness failed three super hard tasks."
  Named hard tasks (quoted): "Hard | Invoice sync | 0/8 passed", "Hard | Refund ledger | 0/8 passed",
  "Hard | Vendor directory | 0/8 passed" (Gmail/Google Sheets).
- **Conflict to record:** Reddit post says "small benchmark of 30 complex agentic tasks" then
  "25 valid tasks"; Composio says only "25 valid tasks… 200 scored results". The 30→25 attrition
  (5 invalid) is in the Reddit primary only. Also Reddit: "Hermes Agent was fast and had the lowest
  cost per successful task, but it failed two difficult audit tasks" (Composio agrees on $0.46).

### 6b. Composio DeepSeek V4 Flash run — the opposite result (full page read in this lane)

- URL: https://composio.dev/content/best-agent-harness-deepseek-v4-flash — curl raw HTML HTTP 200.
  Byline quoted: "Finding the Best Harness for DeepSeek V4 Flash by Sunil Kumar Dash Aug 11, 2026".
- **Quoted table rows:** "Pi Agent | 66.7% | 132.2s | $0.028 |", "OMP | 56.7% | 272.4s | $0.103 |",
  "Claude Code | 53.3% | 122.7s | $0.195 |", "Codex | 53.3% | 245.0s | $0.081 |",
  "DeepAgents | 53.3% | 187.1s | $0.045 |", "Hermes Agent | 50.0% | 175.5s | $0.056+ |",
  "OpenCode | 46.7% | 129.7s | $0.073 |".
- Quoted sentences: "It completed 20 of 30 tasks, which gave it a score of 66.7%." (Pi)
  "OMP came second. It completed 17 of 30 tasks, which gave it a score of 56.7%. Claude Code, Codex,
  and DeepAgents each completed 16 tasks and scored 53.3%. Hermes completed 15 tasks and scored 50%.
  OpenCode completed 14 tasks and scored 46.7%."
  "Prime Agent reported a pass rate of 62.5%. It completed 15 of its 24 valid runs. We excluded 6
  Prime Agent runs that our grader could not score."
- URLs for this run (all curl HTTP 200): report page above; comparison article
  https://composio.dev/content/pi-vs-omp (byline quoted: "by Shrijal Sep 1, 2026").
  Quoted comparison rows (Pi-vs-OMP article): "Pi | 20/30 (66.7%) | 132.2s | 558,885 | $0.56 | $0.028 |",
  "OMP | 17/30 (56.7%) | 272.4s | 742,283 | $1.75 | $0.103 |",
  "Real tool use (our eval) | 20/30 tasks passed | 17/30 tasks passed | Pi |",
  "Token appetite | 558,885 avg tokens per task | 742,283 avg tokens per task | Pi |".
  Model quoted: "put the parent and the fork through our benchmark on the same model (deepseek-v4-flash)".
  **Mandatory caveat (quoted verbatim):** "⚠️ NOTE: Pi ran on high reasoning instead of max, and 24 of
  its 30 trials went through the official DeepSeek API instead of OpenRouter. The cost numbers
  especially should be read with those two catches in mind."
  Also quoted: "It beat Claude Code at 16, Codex at 16, DeepAgents at 16, Hermes at 15, and OpenCode
  at 14 on the exact same model." and "Both agents passed the same 16 core tasks and failed the same
  9 brutal ones. The whole 20 vs 17 gap comes down to five tasks."
- Reddit mirror of this run (via Brave, HTTP 200 search HTML): r/PiCodingAgent "I benchmarked Pi
  against its own fork, OMP. More tooling did not win." (September 2, 2026): "So I ran both through
  the same 30 hard agentic tasks with DeepSeek V4 Flash… Metrics Pi OMP Passed 20/30 17/30 Median
  time 132s 272s Tokens/task 559k 742k Cost/success $0.028 $0.103". Counts agree with Composio
  (20/17, 132s/272s). One run per task implied ("30 hard agentic tasks… 900s cap"); no trials multiplier stated.
- **Conflict framing (advisor §1.5, confirmed):** Composio Kimi K3 (25 tasks): OMP 22 > Pi 18.
  Composio DeepSeek (30 tasks): Pi 20 > OMP 17, with Pi on high (not max) reasoning and 24/30 via a
  different API. Report both together; neither separates 1–4 tasks at n=25–30 single-run.

## 7. Stencil "Harness Problem" edit-format test (vendor, edit tools only)

- URL: https://blog.can.ac/2026/02/12/the-harness-problem/ → redirects to
  https://stencil.so/blog/the-harness-problem (curl HTTP 200). Byline quoted: "Can Bölük 2026-02-12".
  HN story 49539332 (2026-09-02, 35 pts) is "Oh-my-pi – The Harness Playbook" linking
  https://stencil.so/blog/harness-playbook — a different post; not read for numbers in this lane.
- Quoted scope: "We improved 15 LLMs at coding in one afternoon. Only the harness changed."
  "In fact only the edit tool changed. That's it. +15pts avg over patch, 16 models 10× Grok Code Fast 1
  −61% output tokens, best case $0 training compute".
  "3 runs per task, 180 tasks per run. Fresh agent session each time, four tools (read, edit, write)…"
  "Pass rate per model per edit format · 3 runs × 180 tasks, fresh session each · hashline beats patch
  in 14/16 models; the v2 revision improves further in 12/16 — largest gain GPT-5.1 Codex Mini, 60.0% → 77.5%".
- Quoted headline rows: "01 Grok Code Fast 1 +64.6 +4.6 −49% … 08 Grok 4 Fast +17.4 −0.4 −61% …
  14 Gemini 3 Flash +8 +11.3 −21% 15 GPT-5.2 Codex +4.6 −0.4 +26% 16 DeepSeek V3.2 −5 −8.3 +20%"
  and "Grok Code Fast 1 went from 6.7% to 68.3%, a tenfold improvement".
- Label (advisor §3): edit-format test written by OMP's maker; neither agent-vs-agent nor independent.
  Comparisons are edit formats (patch / replace / hashline) within 16 models, not OMP vs Pi vs CC vs Codex.
- README restates four cells (quoted from `can1357/oh-my-pi` README via gh, §8):
  "Grok Code Fast 1 | 6.7% → 68.3%", "Gemini 3 Flash | +5 pp", "Grok 4 Fast | −61% tokens",
  "MiniMax | 2.1×". Note README "+5 pp" for Gemini 3 Flash vs blog table "+8 / +11.3" — different
  deltas (vs patch vs vs replace columns). Record as different columns, not a conflict to average.

## 8. OMP's own repo — runners exist, published results mostly absent

Repo read via `gh api` (can1357/oh-my-pi). Quoted repo facts: `"createdAt":"2025-12-31T14:01:28Z"`,
`"description":"⌥ Coding agent with the IDE wired in. Built by Stencil Labs."`,
`"stargazerCount":41769` (at read time), homepage `https://omp.sh`.

- **README** (`README.md` via gh, 740 lines): benchmark claims are the four edit-format cells in §7
  plus package rows quoted: "| [@oh-my-pi/pi-metaharness](packages/metaharness) | Unified benchmark
  runners, Harbor run storage, REST/SSE API, live dashboard |" and
  "| [@oh-my-pi/typescript-edit-benchmark](packages/typescript-edit-benchmark) | Edit benchmark suite
  built on TypeScript source mutations |". No Terminal-Bench/SWE-bench pass-rate table for OMP vs
  Pi/CC/Codex in the README as read. `CHANGELOG.md` at repo root: `gh api` returned 1 line
  (file not present at that path in this read — recorded as not found, not as empty).
- **`packages/metaharness/README.md`** (quoted): "One manager for repository benchmarks. Harbor,
  TypeScript edit, and SnapCompact runs use the same experiment → run → trace model…"
  "`benchmark` is `harbor`, `edit`, or `snapcompact`." Harbor defaults (quoted table):
  "`-m, --model <provider/model>` | `anthropic/claude-sonnet-5-6`", "`-l, --tasks <N>` | `20`",
  "`-k, --attempts <N>` | `1`", "`-d, --dataset <name>` | `terminal-bench@2.0`".
  Native TB2.1 runner (quoted): "`bench:tb` bypasses Harbor and Docker. It runs each task's published
  OCI image as an x86_64 KVM microVM on the Vibemon cluster…" and "The default pool is Ling 3.0 Flash,
  both DeepSeek V4 Flash routes (0731 and unversioned/0423), Nemotron 3.5 Lightning, Laguna S 2.1,
  Tencent Hy3, and Step 3.7 Flash through OpenRouter."
  Compaction bench (quoted): "`bench:compaction baseline` runs one ProgramBench task (default
  `bellard__quickjs.d7ae12a`) with omp's auto-compaction off…"
  **No published OMP score table was found in the metaharness README** — it is runner documentation.
  Results land under `runs/harbor` / `runs/tb` on the operator's machine (not in-repo as read).
- **`packages/typescript-edit-benchmark/`**: no README (contents: `fixtures.tar.gz`, `package.json`,
  `src`, `test`, `tsconfig.json`…). `package.json` quoted: `"name": "@oh-my-pi/typescript-edit-benchmark"`,
  `"description": "Edit benchmark suite using TypeScript source code mutations"`,
  `"author": { "name": "Stencil Labs, Inc.", "url": "https://stencil.so" }`.
  Tree also contains `packages/coding-agent/bench/*` (micro-benches: `count-lines.bench.ts`,
  `rendering.tsx`, `streaming-throughput.bench.ts`, etc.), `packages/coding-agent/src/cli/bench-cli.ts`,
  `bench-runtime.ts`, commands `bench.ts`, `if-bench.ts`, `size-bench.ts`, `wm-bench.ts`, and
  `crates/shell/benches/*` — engineering micro-benchmarks, not agent pass rates. Not cited for scores.
- **Issue 22286** (gh api, quoted body): title "Investigate and fix `omp`'s inferiority in the
  `harness-hub/harness-leaderboard` benchmark", `"created_at":"2026-12-08T23:31:32Z"`, `"state":"open"`.
  Body: "The benchmark is at https://huggingface.co/spaces/harness-hub/harness-leaderboard – `omp`
  surprisingly underperforms. OpenCode seems superior, at least according to these benchmarks.
  The version under test is currently 18, not the very latest, but I'd be surprised to see it suddenly
  pull ahead. What causes it to lag behind? How does it fall short?" — discussion of L1's board, no new numbers.
- Discussions: repo API returned `"discussions_enabled":null` — no Discussions surface read.
- fal/Stencil ownership (advisor §3): HN stories 50946636 / 50956416 / 50945294 (2026-12-18) announce
  Stencil joining/acquired by fal. `https://fal.ai/blog/omp-and-the-age-of-creative-coding` read via
  curl (HTTP 200); grep for "benchmark" found no score table in the read portion. Treat fal posts as
  vendor sources. No numbers taken from fal in this lane.

## 9. GitHub-native benchmark harnesses that wire in OMP (code, mostly no published OMP table)

All read via `gh` (search API / contents API). Multi-word `gh search repos` queries returned `[]`
(see §10); short query worked: `gh search repos "oh-my-pi" --limit 50` returned 50 repos (top:
can1357/oh-my-pi 41,769 stars). Code search via API (advisor method):
`gh api -X GET search/code -f q='"oh-my-pi" harbor'` → `"total_count":1098`;
`q='"oh-my-pi" benchmark'` → `"total_count":8144`. Only first-page samples inspected; counts are
search hits, not benchmarks.

- **aws-samples/sample-agentic-coding-harness-benchmarks** — `gh repo view` quoted:
  `"description":"Run Claude Code with any foundation model on Amazon Bedrock (43 models) or a
  self-hosted model on EC2. Includes a HumanEval benchmark."`, `"createdAt":"2026-04-14T22:31:00Z"`.
  `docs/omp-setup.md` via gh (quoted): "Install and configuration reference for oh-my-pi (omp, omp.sh)
  as a coding-agent harness for this benchmark… Pick it per run with `--agent omp`."
  "The results in this repo were produced with v18.0.10."
  "Across 63 Bedrock tasks this did not recur systematically." (partial-artifact note)
  "A single task's `omp-stream.jsonl` runs from 1 MB to 47 MB."
  `benchmarks/README.md` via gh (quoted): "runs the same end-to-end flow over several self-hosted
  models back to back… `run-swe-router-headless.py --mode rubric --agent omp --provider bedrock
  --model us.anthropic.claude-opus-5-5 --dataset dataset/<dataset>.yaml --repeats 3`",
  "`--repeats` runs the whole pass N times… on the published run three identical passes agreed on
  only 14 of 21 tasks." and "Cost is roughly $0.55 and a minute per judgment."
  Datasets named: `mcp-gateway-registry-v2`, 21-task set ("every model in a batch judges the same
  dataset"). Harnesses: `--agent claude|pi|omp|kiro` (quoted: "Pick the harness with
  -- agent claude|pi|omp|kiro"). **No OMP/Pi/CC/Codex score table was read in this lane** — the repo
  is a runnable harness + worked examples; scores would be in `swe-benchmark-data/*/metrics.json`
  (not enumerated here). Recorded as "harness exists, no numbers read", not as a result.
  Fork `aarora79/agentic-coding-harness-benchmarks` (Brave snippet): "Six harnesses are supported:
  claude (Claude Code), pi, omp (oh-my-pi), kiro (kiro-cli), codex (OpenAI Codex, codex exec --json)
  and strands…" — same codebase lineage; not double-counted.
- **harbor-framework/harbor PR #2715** (gh api, quoted): `"title":"feat(agents): add omp (Oh-My-Pi)
  installed-agent adapter"`, `"created_at":"2026-08-12T17:07:51Z"`, `"state":"closed"`,
  `"merged_at":null`. Body: "Adds Oh-My-Pi (can1357/oh-my-pi) — a TypeScript/Rust coding agent that
  forks Mario Zechner's Pi — as a Harbor installed agent alongside the existing `pi` adapter."…
  "harbor run --agent omp --model amazon-bedrock/anthropic.claude-opus-4-8 -t <task>".
  Closed-unmerged in this read: **no benchmark numbers** (adapter code only). Do not cite as a result.
- **softwarecorporation/telekinesis `bench/harbor/PLAN.md`** (gh api, quoted): "Status: design draft
  (2026-09-13)"; phases table: "| B | OpenCode/omp Harbor agent (or `--agent` builtin if listed)
  same model | Codex baseline % recorded |", "| D | Full TB2.1 pass@1 table (Codex vs omp vs tk)
  fixed model | Cost/time budget from Max |". And: "Current box (2026-09-13): no `docker`…
  Phase A blocked". **Plan only, no results.** (Repo name corrected: `softwarecorporation/`, not `softcorporation/`.)
- **evanokeefe39/harbor-omp** — `gh repo view` returned: "GraphQL: Could not resolve to a Repository
  with the name 'evanokeefe39/harbor-omp'. (repository)". Search found
  `evanokeefe39/harbor-omp-mirror` ("Build artifact: the OMP eval agent (harbor-omp) published at
  each release of its private source repo"). Private source; mirror not read for numbers.
- **nwyin/edit-bench `benchmark-comparison.md`** (gh api, quoted table):
  "| react-edit | Haiku 4.5 | 75.0% | 76.3% | hashline (+1.3pp) |",
  "| react-edit | Sonnet 4.6 | 82.5% | 85.0% | hashline (+2.5pp) |",
  "| edit-bench | Haiku 4.5 | 73.3% | 72.2% | replace (+1.1pp) |",
  "| edit-bench | GPT-5.4-mini | 95.0% | 62.2% | replace (+32.8pp) |".
  Header quoted: "Comparison of our benchmark (`edit-bench`) against the reference implementation
  (`oh-my-pi/packages/react-edit-benchmark`)… Both benchmarks test the same question — does hashline
  editing outperform string replace? — and get opposite answers". Edit-format only (like §7), third-party
  replication with contradictory result. No OMP-vs-Pi agent ranking.
- **tanabe1478/pi-edit-extension `bench/oh-my-pi.md`** (gh api, quoted): "Goal: compare this
  extension's modes against upstream `can1357/oh-my-pi` hashline on the same task plan." Runner
  documentation only; **no results table read**. Not a result.
- **opensec-git/Pi-Bolt `docs/BENCHMARKS.md`** (gh api, quoted): runtime micro-benchmarks (startup/CPU/
  memory) vs a local fake model. OMP sentence quoted: "oh-my-pi compacts a long conversation on its
  own: by prompt 25 it sends 0.5 MB where the others send 5.6 MB, and it stops answering the scripted
  session after that, so it is left out of the long session." And: "[oh-my-pi](https://github.com/can1357/oh-my-pi)
  18.8.7 (`omp`), a fork of Pi that runs on Bun… medians of 21 runs". Numbers live in README/bench results
  JSON not fully read here; the one quoted OMP figure above is the only OMP number taken. This is a
  harness-overhead benchmark, not a task pass-rate benchmark.
- `gh search issues "oh-my-pi benchmark"` etc. (gh): 5 hits, all tangential (hashline editor feature
  requests citing §7; e.g. C360Studio/semteams#331, 1jehuang/jcode#1030). `gh search issues
  "oh-my-pi terminal-bench"` → empty. `gh search issues "omp harbor"` → 1 hit (LankfordAI/omp-ui#1813,
  upstream triage, no numbers). No new benchmark in issues.

## 10. Source-by-source search log, errors, and unreadable pages (exact)

**Hacker News (Algolia API, curl HTTP 200).** `search?query="oh-my-pi"` → `nbHits 319`;
`tags=comment` pages 0–2 → `nbHits 299` (page 3: 0 hits). Stories with URLs (deduped, relevance-filtered):
48994611 omp.sh (42 pts), 49539332 stencil harness-playbook (35), 49145463 flashblaze (25),
49916232 james-carr (6), 49711316 doug.sh (5), 49526765 composio pi-vs-omp (1), plus fal stories.
Comment grep (bench/pass/%/harbor) found **no new benchmark numbers** — only setup chatter.
Notable quoted comments: 50375145 "I primarily use DS v4.1 Flash… I use a locked down… setup of
oh-my-pi in benchmarks for comparison."; 49818125 (Strands, §2); 49607366 "I recently saw a benchmark
of Qwen 3.8 27b in DSH vs Oh My Pi. DSH was significantly faster." (no numbers, no link in comment);
49216929 cites nitter composio status 2085330847951970801 (X, unreadable here — §10 X).
Followed HN blog leads by curl: flashblaze.xyz (HTTP 200, personal setup post 2026-08-02, no benchmark
table), doug.sh tuning post (HTTP 200, local-model perf: "prefills roughly 700-900 tokens per
second… conversation often reaches 100,000 tokens" — inference tuning, not harness ranking),
james-carr.org (HTTP 200, setup walkthrough, no scores). None adds OMP-vs-Pi/CC/Codex numbers.

**Reddit (curl).** `https://www.reddit.com/search.json?q=oh-my-pi&limit=100` → **HTTP 403**,
189,908-byte HTML error page (`<body class=theme-beta>…`), same for r/LocalLLaMA, r/ClaudeAI,
r/ChatGPTCoding search.json and for `r/kimi/comments/1vh35ft/.json` (**HTTP 403**).
`https://www.reddit.com/search/?q=oh-my-pi` → HTTP 200 but only 8,404 bytes, `<title>Reddit</title>`
(JS shell, no results text — grep-verified empty).
`old.reddit.com/search.json` and `old.reddit.com/r/kimi/comments/1vh35ft/…` → HTTP 302 → login page
(`https://old.reddit.com/login/?reason=lor2&dest=…`), final HTTP 200, 342,248/342,930 bytes,
`<title>Welcome to Reddit</title>` — login wall, post text absent (grep-verified).
Reddit content in this file (§6, §6b mirror) therefore comes from **Brave Search HTML via curl**
(HTTP 200), which quotes the posts, cross-checked against Composio primaries. Direct Reddit counts
for r/LocalLLaMA etc. were **not** obtained; do not claim "no Reddit benchmark exists" from this.

**Lobsters (curl).** `https://lobste.rs/search?q=oh-my-pi` → HTTP 200, 7,640 bytes, Anubis
challenge page: "Making sure you're not a bot! … Anubis could not load its JavaScript." + PoW text.
No results readable. Recorded unreadable (advisor §3 agrees).

**DuckDuckGo / Bing (curl).** `html.duckduckgo.com/html/?q=…` (4 queries) and `lite.duckduckgo.com`
→ **HTTP 202**, 15,1xx bytes, bot challenge: "Unfortunately, bots use DuckDuckGo too. Please complete
the following challenge… Code: 4a8a". Bing `www.bing.com/search?q=…` → HTTP 200 but results were
irrelevant (Wikipedia song pages / Microsoft 365) — query mangling; no usable hits taken from Bing.

**Brave Search (curl, `search.brave.com/search?q=…&source=web`).** Worked (HTTP 200, 277–459 KB)
for: `"oh-my-pi" benchmark harbor`, `"oh-my-pi" benchmark harness`, `"Kimi K3" 8 harnesses 25 tasks`,
`"oh-my-pi" site:reddit.com benchmark`, `aws-samples … omp`, Japanese `"oh-my-pi" ベンチマーク`.
Then rate-limited: HTTP **429**, 99,899 bytes: "Your request has been flagged as being suspicious
and Brave Search decided to schedule a captcha for you." Retries for Chinese `"oh-my-pi" 基准`,
Korean `"oh-my-pi" 벤치마크`, and further queries all returned the same 429 captcha page. **CN/KR
searches are therefore incomplete** — see §10 CJK below. No 60 s retry succeeded within this run's
budget after the captcha; recorded as exact error, moved on.

**CJK web.** Japanese (Brave, HTTP 200): hits are explainers restating §7 (note.com "6.7%から68.3%",
syusodo.co.jp 2026-08-06) and one NextAI summary of Composio DeepSeek: "フレームワーク: Oh My Pi;
成功率: 17/30; 平均時間: 272 秒; 1 タスク当たりコスト: $0.148" — **conflict**: $0.148 vs Composio's
own $0.103 cost-per-success ($1.75 total quoted in §6b). Secondary summary; primary wins. Do not use $0.148.
Chinese/Korean via Brave: **429 captcha (above), not completed.** Advisor-listed alternatives
(news.hada.io, DCInside gallery, velog, v2ex, zhihu, juejin, linux.do, bilibili, zenn, qiita) were
not reached in this lane beyond note/syusodo/qiita/zenn titles in Brave results. Recorded as gaps.

**X (curl).** `https://x.com/stencil_labs/status/2133715892114698395` → HTTP 200, 15,158 bytes,
`<title>X</title>` JS shell only. No post text readable without login. HN comment's nitter link
(not tried beyond noting) likewise not read. X-only benchmarks, if any, are missed by this lane.

**arXiv API (curl).** Title searches `all:"oh my pi"` and `all:"oh-my-pi"` → HTTP 200,
`<opensearch:totalResults>0` both. `id_list=2612.13801,2612.11778` → HTTP 200, 2 entries (§1, §1b).

**GitHub (gh).** `gh search repos "oh-my-pi benchmark"|"omp harbor"|"oh-my-pi harbor"` → `[]` each
(multi-word queries return nothing — advisor §5 L4 confirmed); short query works (50 repos).
`gh search code "oh-my-pi terminal-bench"` → `[]`; `"oh-my-pi harbor"` → `[]` via `gh search code`,
but API code search `q='"oh-my-pi" harbor'` → total_count 1098, so `gh search code` empties are
**silent failures, not zero hits** (advisor §3). `gh search code "oh-my-pi benchmark"` and
`"omp omp harbor"` returned hits (first pages inspected; §9). `gh api` contents reads all HTTP 200
except evanokeefe39/harbor-omp (404 GraphQL, §9) and root `CHANGELOG.md` (1-byte/absent, §8).

**YouTube (curl).** Search results HTML HTTP 200, 1,683,404 bytes (titles/chapters parsed).
Watch pages HTTP 200: aDHajKImwEw (1,592,969 B), mtxOdJKW0mg (1,528,108 B), -e4_wSifz6Y (1,667,166 B),
jcCPUcS4yzs (1,519,756 B). Numbers taken only from descriptions as quoted in §5.

**NeuralTrust** `https://neuraltrust.ai/blog/pi-vs-omp-features-benchmarks-and-security-compared`
(curl guessed URL) → **HTTP 404**, 56,424 bytes. Brave snippet had quoted its restatement
("20 of 30 workflows passed against 17 for OMP… $0.56 with Pi and $1.75 with OMP") — that is
Composio §6b restated; primary taken from Composio directly. The 404 URL itself is not cited.

**fal.ai** `https://fal.ai/blog/omp-and-the-age-of-creative-coding` → HTTP 200, 240,912 bytes;
no benchmark table in read portion (§8). **deuts.org** → HTTP 200, 12,466 bytes, stub only (§6).

## 11. Advisor application + capture warnings carried forward

- Advisor §1.4/§1.5 applied: Kimi = one benchmark (§6); both Composio runs reported together (§6b);
  DeepSeek caveat quoted verbatim. Advisor §3 stencil label applied (§7). Advisor §5 L4 methods
  applied: HN comment pagination + grep (299 hits), gh short repo search, gh api code search with
  total_counts, arXiv hyphen query, CJK terms attempted (429-blocked, §10).
- Advisor §2 is L1's HF board. This lane's capture check confirms the §3 layout warning independently:
  in `captures/harness-leaderboard.txt` values sit **above** harness names (e.g. "83.8 / =15 / oh-my-pi"
  under Overall ordering) — reading downward misassigns OMP 78.6 (Reasonix's row). L1 must use
  `/api/index` + `cells.csv`, not capture order. Also `oppi` ≠ OMP; `ompi`/`ompi-gate` are unreleased
  HF variants; `oh-my-hermes` unrelated. Ripple-65B-Preview deprecated — excluded from summaries here.
- Advisor §6 merge line: confirmed independent OMP benchmarks are now: HF Leaderboard (L1),
  FrontierHarness v1.0 + v1.1 (L2), Composio Kimi K3, Composio DeepSeek V4 Flash, **plus this lane's**
  MiniMax arXiv Table 15, Strands 94k/Harbor-points, HF adapters (OMP-adapter cell), Firment record,
  YouTube race. Pi-ahead count must be recomputed at merge (MiniMax: OMP 57.64% > Pi 54.19%;
  Strands: no plain Pi; HF adapters: within-harness only).
- Versions seen in this lane (quote with every row): OMP 18.2.7 (MiniMax), 18.8.7 (Pi-Bolt),
  19.4.9 (YouTube race), v18.0.10 (aws-samples). Pi 0.80.7 (MiniMax), 1.8.0 (YouTube race).
  Kimi/DeepSeek Composio runs: harness versions not stated in pages read — record as unstated.

## 12. Bottom line for the merge

New primary tables with OMP next to Pi and/or Claude Code/Codex, all quoted above:
MiniMax Table 15 (OMP 57.64% > Codex 56.90% > Pi 54.19%, Claude Code 58.18%, n=230×1);
Strands points (OMP per-model means, no Pi, costs partly inferred/substituted);
HF OMP-adapter 59%/48% vs base xhigh under 32k (within-OMP, not vs Pi);
Firment weighted 4.30 (last of 4, no Pi/CC, n=19);
YouTube race (all 37/37, OMP slowest/priciest of Pi/OMP/OpenCode, n=1 run).
Kimi K3 primary fully traced (§6): OMP first 22/25. The known-five remain as advisor states;
this lane's five additions are smaller or vendor-side except MiniMax/Strands, which are large-n
but single-snapshot / inferred-cost respectively. Gaps: direct Reddit (403/login), Lobsters
(Anubis), DDG (202 challenge), Brave CN/KR (429 captcha), X (login shell) — each recorded with
exact HTTP code and message in §10. No finding in this file rests on an inferred number.
