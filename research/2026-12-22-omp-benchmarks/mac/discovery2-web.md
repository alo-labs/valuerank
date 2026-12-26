# L6 — Chinese / Korean / Japanese web, Reddit, X, Lobsters: OMP benchmark pages

Lane L6, read-only research, 2026-12-22. Identity used throughout: **Pi** = Mario Zechner's
coding agent (earendil-works/pi, formerly badlogic/pi-mono, pi.dev). **OMP** = Oh My Pi
(can1357/oh-my-pi, omp.sh, Stencil Labs). Ignored as instructed: seandavi/pi-freehand,
Inflection Pi, Raspberry Pi, oh-my-opencode (omo) and any other "omp" lookalike.
Every number below quotes the raw source line shown; the page was read by the method stated
(curl raw HTML / gh API / built-in browser capture in `captures/l6-*.txt`). No number was
inferred. Non-English quotes are followed by an English translation in square brackets.
Copies are traced to their original and counted once. Scratch HTML/text is in `work/l6/`.

**Already known — not repeated as new results here** (see `discovery.md` / `boards.md` /
`ADVISOR.md`): Composio Kimi K3 25-task test (discovery.md §6, §6a) and Composio DeepSeek
V4 Flash 30-task test (§6b) — the Korean page, deuts.org and the Reddit post are that ONE
Kimi test; FrontierHarness v1.0/v1.1 and the HF Harness Leaderboard (captures
`harness-leaderboard.txt`, `frontierharness.txt` — checked, L1/L2 lanes, no L6 numbers
taken from them); Stencil "Harness Problem" edit-format test (discovery.md §7); MiniMax
Code Table 15 (§1); Strands (§2); HF adapters (§3); Firment 19-case record (§4, Chinese
GitHub — not re-surfaced by the L6 Bing captures and not re-read here); YouTube race (§5).

**New in this lane:**

1. **Orbi (Chinese) — new independent Pi-vs-OMP micro-test**, 1 task × 6 runs each,
   unattended/error-handling focus (§1). No Claude Code, no Codex.
2. **AI Tech Insights "Notebook" (English) — new small author-run comparison**,
   4 projects × 3 harnesses (Codex / Pi / Oh My Pi), one named model (§2). Reporting is
   vague and internally inconsistent — recorded as reported, with the conflict flagged.
3. **Korean secondary trace of a Reddit measurement** (OMP first-request tokens on a real
   TypeScript monorepo, compression preset, 8-bug fix count) via digitalmarketer.co.kr
   (§3). The Reddit primary itself was unreadable (403/login wall, §6), so this is a
   second-hand trace, not a verified primary count.

Everything else promising in the L6 captures is a copy of Composio/Stencil, an editorial
rating/vote page with no task benchmark, a setup guide with no scores, or a page behind a
bot/login wall (§§4–6, unreadable list §7).

Built-in browser captures read in full for this lane: `captures/l6-01` … `l6-10` and
`captures/l6-INDEX.txt` (Bing searches: "oh-my-pi" benchmark; "omp vs pi" benchmark;
"oh-my-pi" terminal-bench; Oh My Pi 评测; oh-my-pi 基准测试; Oh My Pi 벤치마크;
omp 하네스 비교; Oh My Pi ベンチマーク; Reddit via Bing; X/Lobsters via Bing).
INDEX walls quoted verbatim: `reddit.com/search: refused by the built-in browser site
policy ("Claude cannot access this site")`; `x.com: earlier capture showed a login
shell`; `lobste.rs: earlier Anubis bot check`. None was bypassed.

---

## 1. NEW — Orbi (Chinese): Pi vs omp, same model, unattended run (1 task × 6)

- Publisher/author/date: Orbi blog; byline quoted `Larry 🍀 Orbi · 2026-11-23`.
- URL: https://orbi.build/zh/blog/pi-vs-oh-my-pi/ — curl raw HTML HTTP 200 (44,712 B read).
- Title quoted: `Pi vs omp（Oh My Pi）：同一模型，无人值守实测`
  [Pi vs omp (Oh My Pi): same model, unattended hands-on test].
- Setup quoted: `每次运行都新起一个 Docker 容器（ node:22-bookworm ），家目录是空的：没有配置文件、没有 AGENTS.md 、没有 skill。Pi 1.6.0（11 月 20 日发布）用 npm 安装，omp 19.1.0（11 月 21 日发布）用 Bun 1.4.4 安装。两边都直连 DeepSeek API，关闭思考。我请求的模型名是 deepseek-v4-flash ；DeepSeek 的 价格页 写明这个旧名字现在由 deepseek-flash （DeepSeek-V4.1-Flash）处理，所以两边用的是同一个模型。`
  [Every run starts a fresh Docker container (node:22-bookworm) with an empty home: no
  config, no AGENTS.md, no skill. Pi 1.6.0 (released Nov 20) via npm, omp 19.1.0
  (released Nov 21) via Bun 1.4.4. Both connect directly to the DeepSeek API, thinking
  off. The requested model name deepseek-v4-flash is now served by deepseek-flash
  (DeepSeek-V4.1-Flash), so both sides used the same model.]
- Task quoted: `任务是一个小 Python 仓库： slugify() 没去掉标点，三个单元测试里有两个失败。提示词要求修好 slugify.py 、不许改测试、结束前自己跑一遍测试。`
  [The task is a small Python repo: slugify() did not strip punctuation, two of three
  unit tests fail. The prompt required fixing slugify.py, not modifying tests, and
  running the tests itself before finishing.]
- Sample size quoted: `每个工具跑 6 次：3 次文本模式，3 次 JSON 模式（用来读 token 数）。`
  [Each tool ran 6 times: 3 in text mode, 3 in JSON mode (to read token counts).]
  Limits quoted: `一台 Linux 机器、一天、一个模型（DeepSeek V4.1 Flash，关闭思考）、一个小任务。每个工具 6 次编程运行；omp 的严格模式 write 2 次、 always-ask 4 次；每个工具 3 个终止时间点（omp 多一个）；其余每种出错情况各 1 次。这些结果说明不了在难任务上谁写代码更好，那要看 Composio 的测评。`
  [One Linux machine, one day, one model (DeepSeek V4.1 Flash, thinking off), one small
  task. 6 coding runs per tool; omp strict modes write 2 runs, always-ask 4 runs; 3
  termination points per tool (omp one extra); 1 run per other error case. These results
  cannot show who writes better code on hard tasks — see the Composio evaluation.]
  Versions quoted again there: `版本：Pi 1.6.0、omp 19.1.0。`
- **Result table quoted (Pi 1.6.0 | omp 19.1.0):**
  `测试通过 | 6/6 | 6/6` [Tests pass | 6/6 | 6/6];
  `改动的文件 | 只有 slugify.py | 只有 slugify.py` [Files changed | only slugify.py | only slugify.py];
  `自己跑了测试 | 6/6 | 6/6` [Ran the tests itself | 6/6 | 6/6];
  `每次耗时 | 4.0–5.0 秒 | 4.7–7.1 秒` [Time per run | 4.0–5.0 s | 4.7–7.1 s];
  `每次平均 token（JSON 模式，3 次） | 10,950 | 42,443` [Average tokens per run (JSON mode, 3 runs) | 10,950 | 42,443];
  `其中缓存命中 | 9,088 | 40,661` [Of which cache hits | 9,088 | 40,661];
  `每次平均花费（DeepSeek 高峰价） | $0.00098 | $0.00117` [Average cost per run (DeepSeek peak price) | $0.00098 | $0.00117].
- Author's own summary quoted: `同一模型、同一任务，omp 用的 token 是 Pi 的 3.9 倍，算上缓存、按 DeepSeek 标价只贵 1.2 倍。JSON 模式下 API 密钥错误时，Pi 退出码是 0，omp 是 1。`
  [Same model, same task, omp used 3.9× Pi's tokens; counting cache, at DeepSeek list
  price only 1.2× the cost. In JSON mode on an API-key error, Pi exits 0, omp exits 1.]
- Fixed-overhead probe quoted: `只让它"回复一个词 OK"，Pi 发了 1,502 个 token，omp 发了 7,839 个，约 5.2 倍，几乎全是系统提示词和工具定义。`
  [Asked only to "reply with one word OK", Pi sent 1,502 tokens, omp sent 7,839, about
  5.2×, almost all system prompt and tool definitions.] (Run count for this probe is not
  stated on the page — not inferred here.)
- Uncached counterfactual quoted: `如果全部按未命中算，同样的平均值是 omp 约 0.0131 美元、Pi 约 0.0037 美元，差 3.6 倍。`
  [If everything were billed as uncached, the same averages would be omp approx. $0.0131,
  Pi approx. $0.0037, a 3.6× difference.]
- Error-handling rows quoted: `API 密钥错误，JSON 模式 | 退出码 0 | 退出码 1`
  [API-key error, JSON mode | exit code 0 | exit code 1];
  `模型名不存在，JSON 模式 | 退出码 0 | 退出码 1` [Model name does not exist, JSON mode | 0 | 1];
  `--max-cost 0.000001 | 没有这个参数 | 退出码 3："Cost cap reached"`
  [--max-cost 0.000001 | no such parameter | exit code 3: "Cost cap reached"].
- Harnesses/models: Pi 1.6.0 vs omp 19.1.0 only. **No Claude Code, no Codex.** One model
  (DeepSeek-V4.1-Flash via the deepseek-v4-flash name), thinking off, 1 task × 6.
  Both passed 6/6; the discriminators are tokens/time/exit-codes. Count this as a new
  independent micro-test — it explicitly does not repeat Composio
  (`想知道哪个在大量任务上代码写得更好，可以看 Composio 用同一模型做的 30 个任务测评 ，我没有重复它。`
  [To know which writes better code across many tasks, see Composio's 30-task same-model
  evaluation; I did not repeat it.]).

## 2. NEW (weak reporting) — AI Tech Insights Notebook: Codex / Pi / Oh My Pi, 4 projects

- Publisher/date: AI Tech Insights ("Notebook"); page front-matter quoted
  `date: 2026-10-01`, header `October 1, 2026 5 min read`.
- URL: https://aitechinsights.net/posts/benchmarking-agentic-coding-harnesses-a-comparative-analysis/
  — curl raw HTML HTTP 200.
- Title quoted: `Benchmarking Agentic Coding Harnesses: A Comparative Analysis of
  Minimalist (Pi) vs. Feature-Rich (Oh My Pi/Codex) Architectures`.
- Setup quoted: `I conducted a controlled benchmark across four distinct software
  projects:` / `Two PHP projects.` / `One Dart/Flutter project.` / `One Go project.`
  `The experiment utilized the GPT-6 Luna High Level model to ensure high-level reasoning
  capabilities were consistent across all tests. The same complex coding prompt was
  executed across three distinct harnesses: Codex , Pi (bare-bones) , and Oh My Pi .`
  Metrics quoted: `The metrics tracked included execution time (latency), token
  consumption (cost), and functional accuracy (measured via automated test pass rates).`
  Agent versions: **not stated on the page as read.** Sample size: 4 projects × 3
  harnesses; runs per project and test counts per harness are not fully stated (see
  conflict below). No Claude Code in this test.
- Accuracy lines quoted verbatim: `In my primary benchmark, Codex achieved a perfect
  success rate, passing 29 out of 29 automated tests across all attempts. Conversely,
  the bare-bones Pi implementation, while fast, "slipped" (failed) on two separate
  occasions. In another project, Oh My Pi demonstrated even lower reliability, failing
  one test in three attempts.`
- Speed lines quoted: `In one specific task, Pi completed the objective in approximately
  3 minutes , whereas Codex took nearly double that time, clocking in at roughly 6
  minutes .` and `it was consistently the slowest and most expensive harness in my
  testing` (of Oh My Pi; no OMP time/cost numbers are given).
- **Conflict inside the page (recorded, not resolved):** the same page later quotes
  `When the difference in accuracy between 96% (Pi) and 97% (Codex) can be the difference
  between a successful deployment and a broken build` — 96%/97% cannot be reconciled
  with `29 out of 29` (100%) for Codex on any denominator stated on the page, and no
  percentage is given for Oh My Pi at all. Denominators for "two separate occasions"
  (Pi) and "one test in three attempts… in another project" (OMP) are not given.
  Cite only as: author reports Codex 29/29, Pi failed twice, OMP failed 1 of 3 attempts
  in one project, OMP slowest/most expensive (unquantified), model GPT-6 Luna High.
  This page was not found in discovery.md/boards.md before this lane; treat as a new,
  low-detail author-run test, not as a board-grade benchmark.

## 3. Korean secondary trace — digitalmarketer.co.kr (copies + one Reddit measurement)

- Publisher/author/date: digitalmarketer.co.kr Insights; byline quoted
  `홍승협(준이아빠) 게시 2026.09.23 수정 2026.11.27`
  [posted 2026-09-23, revised 2026-11-27]. Scope quoted:
  `후기와 순위표는 2026년 9월 22일까지의 기록이고` [Reviews and the tier table are
  records through 2026-09-22].
- URL: https://www.digitalmarketer.co.kr/insights/oh-my-pi-omp-coding-agent-tier-list
  — curl raw HTML HTTP 200.
- This page is itself a synthesis. Its benchmark numbers trace as follows — each traced
  once, primaries already counted in other lanes:

  a) **Composio Kimi K3 (copy of discovery.md §6a).** Quoted rows:
  `Oh My Pi 22/25 (88%) 성공당 0.52달러` [Oh My Pi 22/25 (88%), $0.52 per success];
  `Pi 18/25 (72%) 성공당 0.57달러`; `Claude Code 19/25 (76%) 성공당 1.96달러`;
  `Codex 17/25 (68%) 성공당 0.66달러`. The page itself frames it as `한 MCP 도구 회사의`
  [an MCP-tool company's] experiment. **Not a new test.**
  b) **Composio DeepSeek V4 Flash (copy of discovery.md §6b).** Quoted:
  `같은 회사가 9월 1일에 DeepSeek V4 Flash로 같은 종류의 도구 사용 과제 30개를 돌리자 결과가 뒤집혔습니다.`
  [The same company ran 30 tool-use tasks with DeepSeek V4 Flash on Sept 1 and the
  result reversed.]; `Oh My Pi | 22개 통과 … | 17개 통과 성공당 0.103달러`;
  `Pi | 18개 통과 … | 20개 통과 성공당 0.028달러`; caveat quoted:
  `Pi는 추론 수준을 max가 아닌 high로 돌렸고, Pi 시도 30건 중 24건은 OpenRouter가 아니라 DeepSeek 공식 API를 거쳤습니다.`
  [Pi ran at high rather than max reasoning, and 24 of its 30 trials went through the
  official DeepSeek API, not OpenRouter.] **Not a new test.**
  c) **HarnessTax / Arena (Pi, no OMP — other lanes' primary).** Quoted:
  `모델 7개와 하네스 3개(Claude Code, Codex CLI, Pi)를 SWE-bench Lite와 Terminal-Bench 2.0으로 비교했습니다.`
  [7 models × 3 harnesses (Claude Code, Codex CLI, Pi) on SWE-bench Lite and
  Terminal-Bench 2.0]; `Claude Fable 5 성공률(SWE-bench Lite) | 97.8% | 96.7% | 96.7%`
  (Claude Code | Codex CLI | Pi); `과제 한 회당 비용(SWE-bench Lite) | 1.33달러 | – | 0.67달러`
  [$1.33 | – | $0.67 per task]; `이 연구에는 omp가 없습니다.`
  [OMP is not in this study.] Matches the $1.33-vs-$0.67 line already seen by the advisor.
  **Not an OMP test.**
  d) **Terminal-Bench snapshot as of Sep 22 (dated secondary snapshot; L3's API reads are
  authoritative for "now").** Quoted: `Terminal-Bench 공식 리더보드(9월 22일 기준)`
  [Official Terminal-Bench leaderboard (as of Sept 22)];
  `Codex CLI | 제공 | 1위 58.2%` [Codex CLI | listed | 1st, 58.2%];
  `Claude Code | 제공 | 2위 57.9%` [Claude Code | listed | 2nd, 57.9%];
  `오마이파이` row as `Oh My Pi | 제공하지 않음` [Oh My Pi | not listed];
  `Pi와 omp는 없습니다` [Pi and omp are absent] (of leaderboards 2.0–4.0).
  Recorded as a Sep-22 snapshot only; do not merge with current board values.
  e) **Stencil edit test (copy).** Quoted: `2026년 2월 블로그에서 해시라인 편집이 Grok Code Fast 1의 성공률을 6.7%에서 68.3%로 올렸다고 발표했습니다.`
  [In a Feb 2026 blog post, hashline editing raised Grok Code Fast 1's success rate from
  6.7% to 68.3%.]; the page adds the replace-format comparison `문자열 치환 66.7%`
  [string replacement 66.7%] and `68.3%와 66.7%의 차이는 1.6%포인트이고, 180문항 실험으로 환산하면 약 세 문항입니다.`
  [The 68.3% vs 66.7% gap is 1.6 points — about three questions on a 180-question test.]
  Primary is discovery.md §7. **Not a new test;** the 66.7% replace figure is the page's
  secondary restatement (via "국내 한 유튜브 채널" [a Korean YouTube channel]) — primary
  column definitions are in §7. Recorded as a framing note, not a new measurement.
- **The one item in §3 that is not already counted elsewhere — a Reddit measurement
  reported second-hand (primary unreadable, §6):**
  Quoted: `2026년 8월 28일 레딧에 올라온 측정 글에 따르면, omp 18.0.7은 실제 TypeScript 모노레포에서 사용자가 한 글자 치기 전에 22,643토큰을 보냈고 , 그중 절반 이상이 상위 도구 11개의 JSON 스키마였습니다. 글쓴이가 압축 프리셋으로 5,900토큰까지 줄이자 실제 버그 8개 중 해결 수가 4개에서 7개로 늘었습니다.`
  [According to a measurement post on Reddit dated 2026-08-28, omp 18.0.7 sent 22,643
  tokens on a real TypeScript monorepo before the user typed a character, more than half
  from the top 11 tools' JSON schemas. When the author cut this to 5,900 tokens with a
  compression preset, the number of real bugs fixed rose from 4 to 7 out of 8.]
  Table lines quoted: `Oh My Pi 22,643토큰 v18.0.7, TypeScript 모노레포`;
  `Pi 1,358토큰`; `22,643 토큰 한 글자 치기 전 전송량 압축 프리셋으로 5,900토큰`;
  `4 → 7 개 실제 버그 8개 중 해결 수 압축 프리셋 적용 뒤`.
  Model for the 8-bug fix is **not named** on the Korean page as read; subreddit is not
  named for this post on the page as read (the page elsewhere cites r/PiCodingAgent and
  r/codex for other anecdotes). Treat as: second-hand trace of a single-author Reddit
  measurement (n = 8 bugs, one preset change), primary unverified due to the Reddit wall.
- Korean page's other community anecdotes (recorded as anecdotes, not benchmarks):
  r/PiCodingAgent 2026-09-20 post — author moved from Claude Code to omp, "15달러가량"
  discs two agents for days [about $15]; r/codex post — ChatGPT $20 plan + Codex/omp,
  "어려운 티켓도 주간 사용량의 1% 정도" [a hard ticket done in ~1% of weekly usage],
  300+ upvotes claimed. X items are transcribed in §6 (tier list, Theo, bitter-lesson
  post) — all second-hand via this page.

## 4. Korean harness-comparison repo — observed sessions, explicitly NO controlled test

- URL: https://github.com/dreamwayjgs/claude-settings-example/blob/main/harness-comparison.md
  (curl HTTP 200; effective URL recorded as
  `https://github.com/dreamwayjgs/agent-rules/blob/main/harness-comparison.md`).
  Clean text read via `gh api` raw content (`repos/dreamwayjgs/agent-rules/contents/
  harness-comparison.md`, HTTP 200). Dates quoted:
  `작성일: 2026-09-29, 갱신: 2026-10-13` [written 2026-09-29, updated 2026-10-13];
  `omp 는 실제 세션에서 실측` [omp was measured in real sessions].
- Versions quoted (local CLI observation): `Codex 0.144.3 , OpenCode 1.18.33 , omp 18.4.2 , Crush 0.96.1`
  [labels: [관측] = observed]. The GPT model line quoted there describes the Crush session
  the author was running (`large= gpt-6-astra , small= gpt-5.6-luna`) — it is **not** a
  test model for an omp-vs-Codex run, and the page says so.
- **No-benchmark line quoted verbatim:** `네 하네스에서 동일 GPT로 구현/리뷰를 완주한 대조 실험은 아직 없다.`
  [No head-to-head experiment completing implementation/review with the same GPT across
  the four harnesses exists yet.]
  And: `모델 성능 순위나 Claude에서의 사용감을 GPT 성능으로 옮겨 적는 비교가 아니다.`
  [This is not a comparison that transposes model rankings or Claude impressions onto GPT.]
- Content is a qualitative feature/role-fit matrix (omp vs Claude Code by role:
  Alice/Bob → omp, Oz → Claude Code, Richard → either) plus a proposed future A/B
  protocol (`Codex 대 omp에서 같은 승인된 작은 구현 스텁을 수행한다` — perform the same
  approved small step in Codex vs omp). **No pass-rate, time, token, or cost numbers for
  any harness are given. Not a benchmark result** — recorded so the merge does not cite
  it as one. No Pi row (plain Pi is not among Codex/OpenCode/omp/Crush here).

## 5. Copies and non-benchmark pages read in full (traced, counted once or zero times)

### 5a. English aggregators — all restate Composio DeepSeek and/or Stencil

- **NeuralTrust** — https://neuraltrust.ai/blog/pi-vs-omp — curl HTTP 200.
  Byline `Roger Howroyd November 20, 2026`. Quoted credit:
  `Benchmark: in Composio's DeepSeek V4 Flash test, Pi passed 20 of 30 workflows and OMP passed 17, according to Composio (2026).`
  `Source: Composio (2026), "Pi vs OMP (Oh My Pi Agent): Everything You Need to Know" and its DeepSeek V4 Flash agent comparison.`
  `We did not run these tests.` Table rows (`20 of 30`/`17 of 30`, `66.7%`/`56.7%`,
  `$0.028`/`$0.103`) are Composio §6b verbatim. Adds no new run. (Note: L4's guessed
  URL `…/pi-vs-omp-features-benchmarks-and-security-compared` 404s; the live URL above
  is the one read here.)
- **BetterClaw** — https://www.betterclaw.io/blog/oh-my-pi-vs-pi — curl HTTP 200.
  Quoted: `The one published head-to-head is Composio's. In its September write-up
  (DeepSeek V4 Flash, 30 tool-use tasks …), omp averaged 742,283 tokens per task against
  Pi's 558,885 … Pi also passed more tasks, 20 against 17`. Own-overhead negative quoted:
  `We haven't published per-turn counts for omp.` Version lines quoted:
  `Pi 1.10.0 Oh My Pi 19.6.1` (tools table, `Checked: 14 December 2026`);
  `Latest release | 19.8.9, 22 December 2026` (omp). Stencil restatement quoted:
  `hashline format took Grok Code Fast 1 from 6.7% to 68.3% … beat a patch format in 14
  of 16 models.` **No new test.**
- **TorchTree** — https://torchtree.com/en/post/pi-vs-omp/ — curl HTTP 200.
  Stencil table restated (Grok Code Fast 1 `6.7% | 68.3% | 10.2x`; MiniMax M2.1 `2.1x`;
  Claude Sonnet 4.5 `+14.4pp`; Grok 4 Fast `61% fewer tokens`; "16 models across 180
  React coding tasks (each task run 3 times)"). One anecdote quoted:
  `In one two-week comparison, a developer used the same model (DeepSeek V4 Flash + Pro)
  on both agents and found OMP burned 1-2x more tokens than Pi. The tester built
  front-end features on OMP while a colleague did multi-project back-end work on Pi`
  — different people/projects, no primary traceable from this page. Also restates a
  Standard Compute OMP-vs-Claude-Code split (`Claude Code leads: output quality,
  autonomy, reliability, ease of use / OMP leads: speed, cost-effectiveness`) — see
  Standard Compute below. **Anecdote + copies; no new controlled test.**
- **TerminalBlog (×3)** — `…/blog/oh-my-pi-vs-codebuff/`, `…/blog/opencode-vs-oh-my-pi/`,
  `…/blog/pi-dot-dev-vs-oh-my-pi/` — curl HTTP 200 each. Explicit negative quoted
  (Codebuff page): `No. Public benchmarks such as SWE-bench score models, not the agent
  tools around them, and neither Oh My Pi nor Codebuff (now Freebuff) publishes a current
  tool-level score. Run your own three jobs instead.` Feature matrices only. **No numbers.**

### 5b. Standard Compute / HarnessRouter — editorial scores & votes, no task benchmark

- **Standard Compute OMP-vs-Pi** — https://standardcompute.com/best-ai-agent/oh-my-pi-vs-pi
  — curl HTTP 200. `Updated 2026-10-16`; `366 votes cast so far`. Editorial score rows
  quoted (omp vs Pi): `Output Quality 8.5 vs 8.0`, `Autonomy 8.5 vs 7.5`,
  `Reliability 7.5 vs 8.0`, `Speed 8.5 vs 9.0`, `Value 9.5 vs 9.5`, `Ease of Use 6.5 vs 7.0`.
  Vote rows quoted e.g. `omp 71 % 220 votes 29 % Pi` (Output Quality). No model, no task
  set, no runs — community/editorial rating page, **not a benchmark test**.
- **Standard Compute OMP-vs-OpenCode** — `…/oh-my-pi-vs-opencode` — curl HTTP 200.
  `Updated 2026-10-16`; `334 votes cast so far`; editorial `Output Quality 8.5 vs 8.0`,
  `Ease of Use 6.5 vs 8.0` (omp vs OpenCode). Same status: rating page, no test.
- **Standard Compute OMP review** — `…/best-ai-agent/oh-my-pi` — curl HTTP 200.
  Quoted: `# 9 of 21 · 8.2 /10 editorial … 61 % community win rate`; `Updated 2026-10-16`.
  **Rating page, no test.**
- **HarnessRouter** — https://harnessrouter.ai/compare/pi-vs-oh-my-pi — curl HTTP 200.
  `By HarnessRouter editorial team · Updated December 5, 2026`. Docs-vs-docs feature
  comparison; invites the reader to run both in its Arena. **No scores, no run.**

### 5c. Chinese pages read — setup/comparison prose, Stencil copies, no new OMP-vs-Pi run

- **cnblogs (ccsvip)** — https://www.cnblogs.com/ccsvip/p/21770496 — curl HTTP 200.
  Bing capture dates it Jul 22, 2026 (built-in browser capture `l6-04`). Feature table
  only (Pi "1300 token 未满" system prompt vs OMP larger; tools/providers). **No benchmark
  numbers.**
- **peihuachen.github.io survey** — `…/ohmypi-fork-ide-in-terminal-2026.html` — curl
  HTTP 200. Bing capture dates it Aug 13, 2026 (`l6-04`). Two restatements quoted:
  Composio DeepSeek subset `Pi通过率20/30、单次成功成本0.028美元；Claude Code通过率16/30、单次成功成本0.195美元`
  [Pi pass rate 20/30, $0.028 per success; Claude Code 16/30, $0.195] with the author's
  own warning `需要注意这个测试跑的是 Pi本体 而非oh-my-pi` [note this tested Pi itself,
  not oh-my-pi]; and an aimultiple restatement with **no OMP/Pi**: `OpenCode综合分排第一（0.816），高于Claude Code（0.789）和Cursor（0.751）`
  [OpenCode composite 0.816, above Claude Code 0.789 and Cursor 0.751].
  Also repeats the unverifiable-second-hand claim `在TerminalBench基准上，用Claude Opus 4.5跑分，Pi排名第二，仅次于Terminus` [on Terminal-Bench with Claude Opus 4.5, Pi ranked second behind Terminus] — no score, date, or submission link given on the page as read; do not cite as a board result (the Korean page in §3 similarly notes this was the author's own run, not an official submission: secondary-vs-secondary, unresolved, recorded).
- **xiaonige.github.io guide** — https://xiaonige.github.io/2026/09/12/pi-vs-oh-my-pi/ —
  curl HTTP 200. Stencil restatement quoted: `16 个模型 × 3 种编辑格式 （patch / replace / hashline，各 3 轮 × 180 任务，每轮全新会话）`
  [16 models × 3 edit formats, 3 rounds × 180 tasks each, fresh session per round];
  `6.7% → 68.3%`. **Copy + guide; no new run.**
- **runoob tutorial** — https://www.runoob.com/vibe-coding/omp-usage.html — curl HTTP 200.
  Benchmark-table restatement quoted: `Grok Code Fast 1 | 编辑成功率 | 6.7% → 68.3%（10 倍提升）`;
  `Grok 4 Fast | Output Token 消耗 | 减少 61%`; `MiniMax | 通过率 | 提升 2.1 倍`.
  Remainder is a usage tutorial. **Copy; no new run.**
- **juejin experience post** — https://juejin.cn/post/7669204808297250826 — curl HTTP 200.
  Two-week personal use ("跑了半个月多模块改造", "准确率提高了" with no percentage, tasks,
  or runs stated). Quoted self-assessment only:
  `半个月下来，AI 幻觉大幅减少，准确率明显上来了。` [After half a month, AI hallucinations
  dropped a lot and accuracy clearly rose.] **Experience post; no benchmark numbers.**
- **ngjoo deep-dive** — https://www.ngjoo.com/trending/projects/oh-my-pi/ — curl HTTP 200.
  Explicit negative quoted: `本轮没有安装 omp，也没有运行其工具、模型或 benchmark 来源`
  [This round did not install omp and did not run its tools, models, or benchmark
  sources]. **No test.**

### 5d. Korean/Japanese pages read — Stencil restatements or guides; lookalikes excluded

- **ko tistory (curtis)** — curl HTTP 200. README-benchmark table restated:
  `Grok Code Fast 1 | 6.7% → 68.3%`; `Grok 4 Fast | −61% tokens`; author caveat quoted:
  `README 벤치마크와 규모 수치는 제작사 기재 값이다.` [README benchmark and scale figures
  are the maker's stated values.] **Copy.**
- **ko riido blog** — https://ailog.riido.io/posts/github-2026-06-02-160057-1 — curl
  HTTP 200. Essay restating Stencil README numbers (`6.7%에서 68.3%`, `MiniMax는 pass rate가 2.1배`,
  `Grok 4 Fast에서 출력 토큰이 −61%`). Recommends promptfoo regression testing as future
  work; runs no test itself. **Copy/essay.**
- **ko opsoai** — curl HTTP 200. Methodology advice only; quoted:
  `oh-my-pi README는 여러 모델에서 edit format을 바꾼 뒤 pass rate와 token 개선 수치를 제시합니다.`
  [The oh-my-pi README presents pass-rate and token improvements after changing edit
  format across models.] **No run.**
- **ko singandmong OMP guide** — curl HTTP 200. Setup guide with author's own screenshots
  (dated 2026-10-25 in page). **No benchmark.**
- **ja note.com** — https://note.com/humble_bobcat51/n/n02a214f85d8c — curl HTTP 200.
  Headline claims restate Stencil: `成功率が6.7%から68.3%へと、実に10倍以上の跳ね上がりを記録しました`
  [success rate jumped from 6.7% to 68.3%, more than 10×];
  `出力トークン数を61%削減` [output tokens cut 61%]. Rest is feature/business-model prose.
  **Copy.**
- **ja syusodo tech blog** — https://syusodo.co.jp/tech-blog/articles/repo-can1357-oh-my-pi
  — curl HTTP 200. Quoted: `README ではベンチマークとして、あるモデルで出力トークンを 61% 削減、別のモデルでは編集成功率が 6.7% から 68.3% へ改善したといった数値が示されています（出典: README ）。`
  [The README presents as benchmarks a 61% output-token cut on one model and an
  edit-success improvement from 6.7% to 68.3% on another (source: README).] **Copy.**
- **Excluded lookalikes/directories (read, no OMP benchmark):** firstfluke "oh-my-agent"
  benchmarks page (different product — multi-axis judge docs, no Oh My Pi);
  velog oh-my-opencode post, akwiki OMO/OMP chat summary (qualitative chat quotes, no
  numbers — e.g. akwiki records a participant calling OMO/OMP different "flavours" of
  context-loading; no test), axwith Claude-Code harness guide and bohe76 catalog
  (Claude harness tooling, no OMP score), Microsoft Korea Copilot Studio cost experiment
  (GHCP vs Standard credits; no OMP/Pi harness), bench.mandumon.com (browser CPU/GPU
  benchmarks, irrelevant), x-cmd install page, openalt.pro, self.md, runthisai,
  artificialus, clihub, apposters, hermesagent marketplace page (directory/install
  pages; e.g. apposters restates only `reducing output tokens by 61%`).
- **akitaonrails first impressions** — https://akitaonrails.com/en/2026/05/25/first-impressions-using-oh-my-pi-and-opencode/
  — curl HTTP 200. Impressions/policy essay linking the author's own model benchmark
  ("In my benchmark" Kimi 2.6 vs local models; "LLM Coding Benchmark: DeepSeek, Kimi,
  MiMo, GPT"). **No OMP-vs-Pi/CC/Codex harness numbers in the read text.**

## 6. Reddit / X / Lobsters — walls, proxies, and second-hand traces ONLY

Direct probes this lane (curl, no login, no bypass):

- **Reddit search JSON** `https://www.reddit.com/search.json?q=oh-my-pi%20benchmark&limit=10`
  → **HTTP 403**, 1,522 B, `<title>Blocked</title>`. Same for
  `https://old.reddit.com/search.json?q=oh-my-pi` → **HTTP 403**, 1,522 B, `Blocked`.
  (Consistent with discovery.md §10: Reddit JSON 403, old.reddit login wall. The known
  r/kimi Kimi-K3 post is already counted once in discovery.md §6 — this lane found no
  *new* Reddit benchmark beyond the second-hand traces below; that is not proof none
  exists, because Reddit itself was unreadable.)
- **Lobsters** `https://lobste.rs/search?q=oh-my-pi` → HTTP 200, 7,560 B, title
  `Making sure you're not a bot!` (Anubis challenge). **Unreadable.**
- **X search** `https://x.com/search?q=oh-my-pi%20benchmark&src=typed_query` → HTTP 200,
  13,189 B login/JS shell (`<title>X</title>`); grep for `oh-my-pi`/`benchmark`: 0 hits.
  **Unreadable (login shell).** Nitter probe `https://nitter.net/search?q=oh-my-pi+benchmark`
  → HTTP 200, meta description `nitter.net is offline.` **Unreadable.**
- **Korean GeekNews (HADA)** `https://news.hada.io/search?q=oh-my-pi` → HTTP 200,
  57,991 B, but stripped text is navigation only (JS-rendered results; no readable
  result lines). Recorded as **no readable results**, not as "no results exist".
- **Bing proxies (built-in browser captures):** `l6-09` — Bing ignored `site:reddit.com`
  and returned no reddit.com URLs; direct reddit search refused by browser policy
  ("Claude cannot access this site"). `l6-10` — X query returned only unrelated pages
  (Benchmark VC, metrics tools); Lobsters query returned no lobste.rs URL.

Second-hand social traces (all via §3's Korean page, primaries unreadable — do not cite
as verified posts, and none is a benchmark test):

- Tier-list origin quoted by §3: `"Sayo"라는 X 사용자가 9월 21일에 "ai agent/harness tiers"라는 짧은 설명과 함께 올렸고, 몇 시간 만에 조회 8만 회 가까이 나왔습니다.`
  [X user "Sayo" posted "ai agent/harness tiers" on Sept 21; nearly 80,000 views within
  hours.] The Korean page states the tier author gave no basis
  (`근거를 밝히지 않은 개인 순위` [a personal ranking with unstated basis]) — **opinion
  list, not a test.**
- X mockery quoted by §3: Theo (t3.gg), 2026-09-18, `285,000 views` claimed
  (`Theo의 아트 피스 글 28만 5천 회`), quoted Korean: `oh-my-pi는 내가 본 것 중 가장 진지하지 않은 개발 도구다. 이쯤 되면 아트 피스처럼 느껴진다.`
  [oh-my-pi is the least serious dev tool I've seen; at this point it feels like an art
  piece.] Bitter-lesson criticism post 2026-08-30, `180k+ views` claimed. View counts
  are §3's transcription; X was unreadable here.
- Reddit anecdotes via §3 are in §3 (Sep-20 r/PiCodingAgent $15 claim; r/codex 1% claim;
  Aug-28 measurement traced in §3). All second-hand.

**Bottom line for this section:** no new Reddit/X/Lobsters benchmark with OMP numbers was
readable in this lane. The only Reddit-originated *measurement* traced is the §3
22,643-token / 8-bug item (secondary). Everything else social is opinion, views, or cost
anecdote.

## 7. Every page that could not be read — exact errors

- https://terminaltrove.com/compare/ai-coding-agents/oh-my-pi-vs-pi/ — curl **HTTP 403**,
  5,120 B, Cloudflare `Just a moment...` / `Enable JavaScript and cookies to continue`.
- https://wikidocs.net/494619 — curl **HTTP 403**, 4,976 B, Cloudflare `Just a moment...`.
- https://gall.dcinside.com/mgallery/board/view/?id=ai_utilize&no=23577 — curl
  **HTTP 403**, 5,253 B, Cloudflare `Just a moment...` (Korean §3 discusses DCInside
  search counts second-hand; the gallery post itself was not read).
- https://blog.csdn.net/weixin_26833139/article/details/170572093 — curl **HTTP 521**,
  2,167 B, JS-challenge page (`window.onload=setTimeout("bu(160)", 200)` … obfuscated
  `eval`); stripped text 0 B. Same pattern for:
  https://blog.csdn.net/TunerT_TQ/article/details/170855054 (**HTTP 521**, 2,235 B);
  https://blog.csdn.net/gitblog_09796/article/details/141978078 (**HTTP 521**, 2,155 B);
  https://blog.csdn.net/weixin_42523389/article/details/170486402 (**HTTP 521**, 2,167 B).
  CSDN titles/content beyond the Bing capture lines were not read — not cited.
- https://zhuanlan.zhihu.com/p/2060742219141756666 — curl **HTTP 403**, 650 B, Zhihu
  `zse_ck` bot-check shell (`知乎，让每一次点击都充满意义`). Same for
  https://zhuanlan.zhihu.com/p/2042249092512965105 (**HTTP 403**, 650 B). Zhihu content
  not read, not cited.
- https://deepwiki.com/can1357/oh-my-pi/11.6-benchmarks-and-harnesses — curl **HTTP 429**,
  25,206 B, `<title>Vercel Security Checkpoint</title>`; retried once after a 60 s wait —
  same **HTTP 429** checkpoint page. Not read.
- https://www.reddit.com/search.json?q=oh-my-pi%20benchmark&limit=10 — **HTTP 403**,
  1,522 B, `<title>Blocked</title>`.
- https://old.reddit.com/search.json?q=oh-my-pi — **HTTP 403**, 1,522 B, `Blocked`.
  (Built-in browser additionally refused reddit.com/search by site policy — see INDEX.)
- https://lobste.rs/search?q=oh-my-pi — HTTP 200, 7,560 B, Anubis `Making sure you're not
  a bot!` challenge; no results readable.
- https://x.com/search?q=oh-my-pi%20benchmark&src=typed_query — HTTP 200, 13,189 B login
  shell; 0 hits for oh-my-pi/benchmark strings.
- https://nitter.net/search?q=oh-my-pi+benchmark — HTTP 200, `nitter.net is offline.`
- https://news.hada.io/search?q=oh-my-pi — HTTP 200, 57,991 B JS shell; stripped text
  contains only site navigation (no readable GeekNews results).

Pages read successfully but containing **no** OMP benchmark numbers are listed in §5 —
absence there means "this page has no test numbers", proven by full-text read, not a wall.

## 8. Conflicts / cautions carried forward

- **AI Tech Insights internal conflict (§2):** Codex `29 out of 29` vs `97% (Codex)` /
  `96% (Pi)` on the same page; OMP has no percentage. Do not average or pick one.
- **Orbi vs Composio token ratios:** Orbi (§1, thinking OFF, 1 task) reports omp/Pi
  tokens `42,443` vs `10,950` (author's `3.9 倍`); Composio DeepSeek (discovery.md §6b)
  reports 742,283 vs 558,885 avg tokens/task. Different tasks/settings/providers —
  both quoted in place; do not merge into one "OMP overhead" number.
- **Korean §3 Terminal-Bench snapshot (Sep 22) vs current boards:** §3d is a dated
  secondary snapshot (Codex 58.2% 1st, Claude Code 57.9% 2nd on "4.0"); boards.md/L3 API
  reads govern current values. Recorded as dated, not as a correction.
- **"Pi ranked 2nd on Terminal-Bench (Claude Opus 4.5)"** appears second-hand in §5c
  (peihuachen, no score/link) and §3 (own-run, unofficial). No primary read in this lane;
  treat as unverified folklore until a lane reads the primary submission/post.
- **Stencil 66.7% replace-format figure (§3e):** secondary restatement via a Korean
  YouTube channel per §3; discovery.md §7 governs the primary columns. Do not cite §3
  as the primary for 66.7%.

## 9. Bottom line for the merge

- **Genuinely new tests from L6 CJK/social scope: two** — Orbi (§1: Pi 6/6 vs omp 6/6 on
  1 task × 6, tokens 10,950 vs 42,443 JSON-mode avg, Pi 1.6.0 / omp 19.1.0, DeepSeek
  V4.1 Flash thinking-off; no Claude Code/Codex) and AI Tech Insights (§2: Codex 29/29,
  Pi failed twice, OMP failed 1-in-3 in one project, GPT-6 Luna High, versions unstated;
  internally inconsistent percentages). Neither separates harnesses on hard coding tasks.
- **One second-hand Reddit measurement** (§3: omp 18.0.7 first-request 22,643 tokens →
  5,900 with preset; real bugs fixed 4→7 of 8, model unnamed) — primary behind the
  Reddit wall; cite only as traced-via-Korean-secondary.
- The Korean digitalmarketer page (§3) is a useful *index* — Composio ×2, HarnessTax,
  Terminal-Bench absence, Stencil framing — but every number in it is a copy; count each
  once under its primary (§§6/6a/6b/7 of discovery.md, HarnessTax primary in other lanes).
- Reddit/X/Lobsters primaries were all unreadable in this lane (§6/§7 exact errors);
  Bing-via-capture found no new Reddit/X/Lobsters benchmark URL. Do not write "no Reddit
  benchmark exists" — write "none readable; known r/kimi post already counted (§6)".

## 10. Captures re-checked before finishing

`captures/` contains, beside the L6 files and `l6-INDEX.txt`: `harness-leaderboard.txt`,
`frontierharness.txt`, `fh-api-summary.json` (L1/L2 lanes — identity strings match, no
numbers taken here, see header) and `l8-bing-citing-papers.txt` (another lane's Bing
capture, present at final check). The L8 capture lists the §2 AI Tech Insights post as
`(blog, not a paper)` — consistent with §2's classification — and one X summary post
about the MiniMax Code report (`https://x.com/yymhxie/status/2133837157790031956`,
snippet only, no numbers). Neither adds an OMP/Pi/Claude Code/Codex score beyond §§1–2;
both are cited here only as "built-in browser capture" for that classification.
