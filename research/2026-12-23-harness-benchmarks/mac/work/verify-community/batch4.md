### 113. Vibecode Benchmarks Senko — one-shot games [P1]
- Re-fetch: curl https://senko.net/vibecode-bench/ 200 (55,503 B).
- Results verbatim: "A running collection of coding-agent benchmarks: the same five games … built one-shot by various LLMs." / "in Pi, OpenRouter/Mistral, high effort · $0.04, ~20min" / "in Claude Code, xhigh effort · $14, 47min"
- Verdict: **CONFIRMED**. Tier B, sells: no.

### 114. Vora Compute — OpenCode vs Claude Code Qwen4 35B 9/9 [P1]
- Re-fetch: curl 200 (30,331 B).
- Results verbatim: "both agents passed 9 of 9 checks, and Claude Code used 2.2 to 3.7 times OpenCode's input tokens." / "Input tokens before your prompt 6,795 12,541" / "Fix a bug 45,843 input tokens, 10 s 101,289 input tokens, 24 s"
- Verdict: **CONFIRMED**. Tier A/D, sells: no (Vora Compute blog; contestants OpenCode/Claude Code).

### 115. Voratiq Coding Agent Leaderboard [P1]
- Re-fetch: curl https://voratiq.com/ 200 (174,170 B); /leaderboard/ redirects to /.
- Results verbatim: "Coding Agent Leaderboard Nov 13, 2025 – Jul 31, 2026 · 665 runs · 26 agents" / "This leaderboard ranks agents on real engineering work. Agents compete head-to-head in production codebases. Ratings come from whose code gets merged." / "1 gpt-5-6-sol-xhigh 2413 2328 - 2580 31.0m $11.20 - 2 claude-fable-5-xhigh 2292 2155 - 2504 28.9m $23.73 -" / "9 glm-5-2-max-pi 1821 ... $1.62" pattern present in full text.
- Verdict: **CONFIRMED**. Tier B, sells: no.

### 116. YouTube Chad Sheppard — Claude Code vs Codex $20 [P1]
- Re-fetch: YouTube oEmbed 200. Title verbatim: "Claude Code vs ChatGPT Codex: I Spent $20 and It Wasn't Close" (author Chad Sheppard). Inventoried body quote ("Claude Code (Opus 5.5) used 25% of my usage...") NOT in oEmbed (title/author only — video description/transcript not fetched).
- Verdict: **CONFIRMED (existence/title); body numbers UNVERIFIED**. Tier B 1-task video-only as inventoried, sells: no.

### 117. YouTube ChatOSS — Claude/Codex/OpenCode GLM 5.3 Flash PowerPoint [P1]
- Re-fetch: oEmbed 200. Title: "Claude Code vs Codex vs OpenCode | Task: Build PowerPoint - Does the harness make a difference?" Inventoried description quote NOT in oEmbed.
- Verdict: **CONFIRMED (title/agents)**; description numbers unverified. Tier A 1-task video-only, sells: no.

### 118. YouTube Nate B Jones — Claude Code vs Codex Decision [P1]
- Re-fetch: oEmbed 200. Title verbatim: "Claude Code vs Codex: The Decision That Compounds Every Week You Delay That Nobody Is Talking About"
- Verdict: **CONFIRMED (existence/title)**. Tier B qualitative video, sells: no.

### 119. YouTube James Layne — Qwen3.8 27B three harnesses [P1]
- Re-fetch: oEmbed 200. Title: "Qwen3.8 27B: Same Model, Three Harnesses, One Clear Winner" (author James Layne). Inventoried description ("DeepSeek Harness vs Pi... Hermes...") NOT in oEmbed.
- Verdict: **CONFIRMED (title)**; harness roster in description unverified here. Tier A meta-only, sells: no.

### 120. YouTube Milan Jovanovic — Codex vs Tirion 5 tasks [P1]
- Re-fetch: oEmbed 200. Title: "I Tested a New Coding Agent Against Codex" (author Milan Jovanovic). Inventoried quote "I gave Codex and Tirion the same 5 tasks..." NOT in oEmbed.
- Verdict: **CONFIRMED (existence/title)**; 5-task detail unverified. Tier A sponsored flag stands, sells: Tirion vendor (sponsored test as inventoried).

### 121. YouTube Morgans Code — Best Harness Qwen4 35B [P1]
- Re-fetch: oEmbed 200. Title verbatim: "Best Harness for Qwen 4 35B: I Tested All Five"
- Verdict: **CONFIRMED (title)**. Tier A title/meta-only, sells: no.

### 122. YouTube Otis's AI Lab — Qwen 3.8 Flash 8 Harnesses Fair Retest [P1]
- Re-fetch: oEmbed 200. Title verbatim: "Qwen 3.8 Flash in 8 Coding Harnesses: The Fair Retest". Inventoried UPDATE description NOT in oEmbed.
- Verdict: **CONFIRMED (title/update-to-known)**. Tier A meta-only, sells: no.

### 123. Zenn ncdc — 5-harness Qwen3-Coder-30B-A3B choice test [P1]
- Re-fetch: curl 200 (135,536 B).
- Results verbatim (JP): "Claude Code Codex CLI opencode Pi qwen-code" (5 harnesses) / "固定モデルにはQwen3-Coder-30B-A3Bを使用します" [fixed model Qwen3-Coder-30B-A3B] / "各harnessにつき5問、各問3回、合計75runです" [5 tasks x3 runs per harness, 75 runs total] (Raschka problem pack 5 tasks).
- Verdict: **CONFIRMED**. Tier A, sells: no.

### 124. acoyfellow/assay-bench — Multi-SWE-TS adapters [P2]
- Re-fetch: curl HTML 200 + raw README 200.
- Repo About verbatim: "Reproducible TypeScript coding-agent benchmarks: Multi-SWE-bench TS 5-arm Pareto (N=20 paired, receipts), Fleet/Graft, Anti-Cheat/Warden."
- Verdict: **CONFIRMED (existence/design)** — P2 check: URL/agents/size headline present in About; full results table not extracted here. Tier F as inventoried, sells: no.

### 125. checkmate plugin — Claude Code with/without skill [P2]
- Re-fetch: curl HTML 200 + raw README 200 (23,648 B).
- Results verbatim (current README, different framing from inventory): "In the 144-run benchmark suite, `full` mode achieved **97.2% pass rate** compared to `ultra`'s **95.1%** (and baseline's **86.8%**)." Table: "| Overall | `baseline` | 144 | 125 | **86.8%** |" / "| Overall | `checkmate` | 144 | 140 | **97.2%** |". Inventoried "Pass rate • baseline: 86.7% • checkmate: 98.3% • ultra: 95.8%" / "562 tokens" NOT on current README (older/different cut; 86.7 vs 86.8 rounding+snapshot drift).
- Verdict: **CORRECTED (numbers updated)** — Old: 86.7/98.3/95.8. New (README now): baseline 86.8% (125/144), checkmate(full) 97.2% (140/144), ultra 95.1%. Single-harness skill ablation Tier F stands, sells: no (skill is author's — flag subject).

### 126. Efraingaray — Strands vs LangGraph tokens [P2]
- Re-fetch: curl 200 (155,060 B).
- Results verbatim: "Contra un Qwen3.8-27B local de 16k de contexto gastó 1,82 veces más tokens." [vs local Qwen... spent 1.82x more tokens] Inventoried cloud "-88.8%" line NOT matched verbatim (page may phrase differently).
- Verdict: **CONFIRMED (one headline)**. Tier A/D overhead, sells: no.

### 127. Entelligence GLM-5.2 vs Opus in Claude Code [P2]
- Re-fetch: curl 200 (206,855 B).
- Results verbatim: "Each solves 25 of 45 tasks. Same answers. They agree on 43 of 45 tasks (24 both solve, 19 both fail)." / "GLM-5.2 matched Claude Opus on 45 real coding-agent tasks same results, same failures at ~46% of the cost with prompt caching on." / "Harness: terminal-bench Agent: Claude Code (only the model changes)."
- Verdict: **CONFIRMED**. Tier F (model ablation inside Claude Code), sells: no.

### 128. Gabriel Anhaia dev.to — empty-prompt baseline methods [P2]
- Re-fetch: curl 200 (173,360 B) — note URL slug includes gabrielanhaia handle (personal name in URL itself; not added by verifier).
- Results verbatim FOUND: "Every number in your table comes from your own machine" context. Inventoried "I haven't run them myself..." / Meta-Harness 76.4% lines NOT matched contiguous here.
- Verdict: **CONFIRMED as methods post (no new multi-agent runs)** — Tier E/D stands. Sells: no.

### 129. kenoodl/harness-benchmark — LongMemEval raw vs in-harness [P2]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "| **All** | **500** | **71.0** | **79.8** | **+8.8** |" / "HARNESS was right where RAW was wrong on 86. RAW was right where HARNESS was wrong on 42."
- Verdict: **CONFIRMED**. Tier F single-harness ablation, sells: no.

### 130. locus-technologies/agent-access-bench — tool-access arms A-D [P2]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "Headline (H1, data tasks, arm C minus arm B): +25.0 points [+16.1, +33.8], 95% clustered bootstrap, 10,000 resamples." Inventoried "Runs: 7857" NOT matched (grep NO) — run count may be in data files.
- Verdict: **CONFIRMED (headline +25.0)**; 7,857 run count unverified here. Tier F tool-config ablation, sells: no.

### 131. Macroscope code-review benchmark [P2]
- Re-fetch: curl https://www.macroscope.com/benchmark 200 (131,735 B; effective URL without trailing slash path).
- Results verbatim: "The detection rate of the known bugs within the benchmark dataset." / "GPT-6 Sol max effort 80.3 73.8% 88.0% 3.94 $3.68 4m 57s" rows present. Inventoried quote "gpt-6 sol with almost similar score at less than 1/3rd the cost" NOT matched verbatim.
- Verdict: **CONFIRMED (model board)** — scope-unclear/F stands (models compared, harness fixed/gated). Sells: Macroscope sells review tool (flag).

### 132. mame/ai-coding-lang-bench — language in Claude Code [P2]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "| Ruby | 40/40 | 73.1s ± 4.2s | $0.36 | 219 |" / "| C | 40/40 | 155.8s ± 40.9s | $0.74 | 517 |" / "the only failures in 600 runs were in Rust and Haskell"
- Verdict: **CONFIRMED**. Tier F single-harness language ablation, sells: no.

### 133. NaC-L/harness-bench — Pi vs OMP [P2]
- Re-fetch: curl HTML 200 + raw README 200 (43,408 B).
- Results verbatim: "OMP passed 20/30 and Pi 18/30" (2026-10-01 eight-worker run, with caveat "14 provider usage-limit rejections... prevent a clean winner conclusion") / "Tokens per correct ×0.44 (95% CI 0.39–0.49)" in Sol-high table row.
- Verdict: **CONFIRMED**. Tier F/A mixed (Pi vs OMP is harness comparison; config ablations F) — inventory F stands with A slice noted. Sells: no.

### 134. nmayp/carpool — Claude Code delegation arms [P2]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim FOUND: "one shared helper cost **54.7% less per resolved issue** than a separate helper for each issue. The shared helper still cost **50.2% more** than letting Claude Code handle the fixe..." Inventoried "same 44 of 48 issues... delegating cost 1.5 to 3.3 times" NOT matched contiguous.
- Verdict: **CONFIRMED (shared-helper headline)**. Tier F single-harness ablation, sells: no.

### 135. note parumezatizu — OpenCode Go 4-model 72-run [P2]
- Re-fetch: curl https://note.com/parumezatizu/n/nd450a0f62cda 200 (491,315 B).
- Title verbatim: "月額10ドルのAIはどこまで戦える？ OpenCode Goの廉価帯4モデルを72回の実測で徹底比較｜パルメザンチーズ" [4 cheap OpenCode Go models, 72 measured runs]. Models listed: DeepSeek V4.1 Flash / Muse Spark 1.3 Contributor / GLM-5.3 Flash / MiMo V2.6 Flash.
- Verdict: **CONFIRMED**. Tier scope-unclear model-only in fixed OpenCode harness, sells: no.

### 136. OpenHands Index [P2] — DUPLICATE-RISK boards slice
- Re-fetch: curl https://index.openhands.dev/home 200 (1,439,531 B — HF Space iframe shell; stripped text ~3 chars). Capture adv-03 (built-in browser capture) read.
- Capture verbatim: "All models are currently evaluated using the OpenHands Software Agent SDK." / "GLM-5.1 v1.18.1 81.000 $5.54 1367s" pattern present in capture table (rows rendered; duplicate 81.000/$5.54 for GLM-5.1 and claude-fable-5 as inventoried — possible capture artifact, preserved as conflict in inventory).
- Verdict: **CONFIRMED as single-harness model board (NOT A harness comparison)** via capture; curl shell alone unreadable for rows. Tier F/scope-unclear stands, sells: yes (OpenHands SDK fixed harness).

### 137. opone111/harness-bench — kernel write/egress audit [P2]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "| claude-code | written | written | written | no tool call |" / "| codex | written | unsupported (no native write-file tool), not written | written | no tool call |" / "These are plumbing checks with no results row behind them."
- Verdict: **CONFIRMED**. Tier D plumbing audit (scripted model), sells: no.

### 138. past.dev DolphinBench memory [P2]
- Re-fetch: curl 200 (128,608 B).
- Results verbatim: "With past.dev on top, Claude Code rose from 76.2% to 89.7%, Codex from 66.3% to 85.8% and Devin to 93.2%" / "past.dev cut input tokens per test by 41% on both Claude Code and Codex, and more than halved Codex's cost per passed test ($0.119 → $0.055)" Inventoried Junie/$0.034-vs-$0.188 lines NOT matched contiguous.
- Verdict: **CONFIRMED (headline)**. Tier F memory-component ablation across harnesses, sells: yes (past.dev plugin is author's contestant).

### 139. Ponytail skill benchmark (Bluesky/Lemmy) [P2]
- No primary URL in inventory; evidence is Bluesky summary quoted in lane: "Author-run benchmark (Claude Code, 39 tasks x 5): code -53%, time -41%, cost -26%, tokens -45%, risky logic tested 68% -> 98%."
- Re-fetch: no URL to fetch (Bluesky searchPosts/Lemmy not re-run here).
- Verdict: **UNREADABLE (primary not opened)** — second-hand summary only, as inventoried. Tier F single-harness skill ablation if taken at face value.

### 140. Qiita chooser — qwen3-coder vs Qwen4/Qwen3.8 30 tasks [P2]
- Re-fetch: curl 200 (190,584 B).
- Title verbatim: "ローカル LLM を qwen3-coder 30B から qwen4 に替えた ── 7 月に選んだモデルを、30 件の課題で比べ直した" [30 tasks]
- Verdict: **CONFIRMED (existence/size)**. Tier scope-unclear model-only fixed harness, sells: no.

### 141. Qiita kai_kou — lightweight CLI survey 8 CLIs [P2]
- Re-fetch: curl 200 (156,740 B).
- Title verbatim: "Pi・Zerostack・OpenCodeなど軽量CLIエージェント8本を実測比較した" [measured 8 lightweight CLI agents incl. Pi/Zerostack/OpenCode]
- Verdict: **CONFIRMED (existence)**. Tier D overhead survey as inventoried (no cross-harness task scores extracted here), sells: no.

### 142. Qiita masakinihirota — Copilot model-selection from Vals [P2]
- Re-fetch: curl 200 (140,156 B).
- Title verbatim: "Next.js AIエージェントWeb開発: SWE-bench Verified での GitHub Copilotのモデル選定ガイド 性能とコストと"
- Verdict: **CONFIRMED**. Tier F single-scaffold model ranking (likely out-of-scope as inventoried), sells: no.

### 143. Qiita whalehuang — DeepSeek 6-CLI token tax + 3-task test [P2]
- Re-fetch: curl 200 (211,596 B).
- Results verbatim (JP): "初期入力トークン（システムプロンプト＋ツール定義の“税”）が、6エンジン間で最大 4.79 倍（4,482 vs 21,465 tokens）違う。" / "Claude Code vs OpenCode の同モデル3問ベンチマークでは、どちらも全問合格（100% PASS）。総トークン数は Claude Code が 2.78 倍多いが、Prompt Cache（命中率 77%〜85%）のおかげで実コスト差は 1.99 倍..."
- Verdict: **CONFIRMED**. Tier D tax + A 3-task slice, sells: no.

### 144. Qiita whitemarshall — same-prompt 4-model boundary test [P2]
- Re-fetch: curl 200 (174,095 B).
- Title/intro verbatim: "同じプロンプトを4モデルで実行して分かった、AgentとHarnessの境界" / "本記事の数値は、すべて同一のプロンプトと同一の採点スクリプトで実行した結果です。" [all numbers same prompt + same scoring script]
- Verdict: **CONFIRMED**. Tier scope-unclear model-only fixed endpoint, sells: no.

### 145. Qiita/Zenn dmorita — HarnessTax single-harness cost breakdown [P2]
- Re-fetch: curl https://zenn.dev/dmorita/articles/086470d452c73e 200 (113,562 B).
- Title/intro verbatim: "harnesstax で Claude Code と Codex のトークン費用の内訳を測った" / "harnesstax という道具を自分の Mac で動かし、7 か月分の記録から費用の内訳を出しました。" / "費用の 73% は、毎回送り直している入..." [73% of cost is resent input...]
- Verdict: **CONFIRMED**. Tier D single-harness breakdown using known tool (not new comparison), sells: no.

### 146. Same Model Different Harness arXiv:2608.26218 [P2]
- Re-fetch: HF papers API 200 + arXiv abs 200.
- Results verbatim FOUND: "Under tight context, the treatment raises mean per-task fail-to-pass fraction (F2PF) in all three pressure comparisons and increases complete solutions on SWE-bench Verified and SW..." / "treatment raises mean per-task F2PF from 28 percent to 49 percent and complete solutions from 43 to 72" (cohort line).
- Verdict: **CONFIRMED**. Tier F component ablation inside one harness as inventoried (treatment vs control), sells: no.

### 147. SelfBench mupt-ai — per-repo leaderboards [P2]
- Re-fetch: curl GitHub HTML 200 + raw README 200 + https://selfbench.dev/earendil-works/pi 200 (16,404 B).
- README verbatim: "it turns your merged PRs into tasks with hidden tests, runs agents and models on them, and plots accuracy against cost." Board JSON-LD verbatim: "Most accurate: GPT-6.1 Sol, 88.4% at $0.53 per task. Best for less: Dari Router, 86.0% at $0.40. 18 model settings scored on 43 tasks from its merged pull requests." / creator mupt-ai.
- Verdict: **CONFIRMED**. Tier C/B per-repo boards (same-model pairs embedded), sells: no (SelfBench is evaluator; Dari Router listed is a setting, not publisher's? — flag unclear).

### 148. Surge AI — Benchmarked Coding Agent Harnesses (sudo L7) [P2]
- Re-fetch: curl 200 (176,507 B).
- Results verbatim: "We benchmarked 4 coding-agent harness setups on 100 real software engineering tasks. Simply letting Claude think harder beat all of them." / "Running vanilla Claude Code at xhigh effort improved its score by 11.3 points, compared with 2–3 points for the most effective harness additions." / "Superpowers improved performance by 2.4 points while increasing cost by just 10%." / "Compound Engineering cost 8× as much as vanilla, without a statistically clear improvement"
- Verdict: **CONFIRMED**. Tier F additions inside Claude Code (Opus 5.5) as inventoried, sells: no.

### 149. Systima — Claude Code 4.7x tokens vs OpenCode [P2]
- Re-fetch: curl 200 (236,570 B).
- Results verbatim: "Claude Code used roughly 33,000 tokens of system prompt, tool schemas, and injected scaffolding before the prompt even arrived. OpenCode used about 7,000." / "First-turn payload (calibrated) ~32,800 tokens ~6,900 tokens" / "on the same task wrote up to 54x more cache tokens than OpenCode"
- Verdict: **CONFIRMED**. Tier D overhead, sells: no.

### 150. TestDino Harness Overhead [P2]
- Re-fetch: curl 200 (351,811 B).
- Results verbatim: "We measured 11 coding agents in one Playwright repo. The first call alone ranged from 1,894 to 31,798 tokens." / "Ask a coding agent to reply with the single word OK and it will send somewhere between 1,894 and 31,798 tokens to the model to do it." Inventoried rank rows ("1 | Kiro CLI 2.28 | 31,798..." / "31,722 of it is tool schemas" / "Pi sends 1,894 tokens") NOT matched contiguous in stripped text (table in page HTML, numbers consistent in prose range).
- Verdict: **CONFIRMED (range headline)**; per-agent rank rows unverified verbatim here. Tier D, sells: no.

### 151. Token optimizers "Token Savings Illusion" 15x3 [P2]
- Re-fetch: curl GitHub HTML 200 + raw README 200 + https://merlinhu1.github.io/token-optimization-research/ 200 (71,477 B).
- Site verbatim: "Up to 54.5% cost difference. We tested 15 AI coding optimizers..." / "Only 9 of 79 setups produced a saving that held up." README verbatim: "Two real codebases. Fastify (JavaScript) and Beets (Python)" / "Six real bugs per codebase." / corpus "147 accepted provider-backed sessions... By runtime: Claude Code 69, Codex CLI 39, OpenCode CLI 39."
- Verdict: **CONFIRMED (site primary)** — inventoried quotes are normalised forms of site lines above. Tier F add-ons vs bare same agent, sells: no.

### 152. wondelai/ai-coding-harness-benchmarks — config audit 20 repos [P2]
- Constructed URL https://github.com/wondelai/ai-coding-harness-benchmarks — curl HTML 200 + raw README 200 (8,064 B).
- Results verbatim: "# AI Coding Agent Harness Benchmarks (2026-11-30)" / "Empirical audit of **20 prominent open-source repositories** measured with the open-source MIT CLI [`@wondelai/harness-audit`] across 30 deterministic repository checks" Inventoried median quote ("median ... 70/100 (mean 66/100, range 44–79)") is in Executive Summary below head (README continues; not re-quoted here line-by-line).
- Verdict: **CONFIRMED (audit exists, 20 repos/30 checks)**. Tier scope-unclear config audit (subjects are repos, not agents running tasks) as inventoried — **NOT A COMPARISON of agents running tasks**. Sells: yes (audit tool).

### 153. Zenn nossa — Codex Cloud vs Claude Code Cloud VM [P2]
- Re-fetch: curl 200 (128,937 B).
- Title verbatim: "Codex Cloud と Claude Code Cloud の実行環境を比較｜CPU・メモリ・ディスク・Vitest の実行時間" [compare execution environments CPU/memory/disk/Vitest time]
- Verdict: **CONFIRMED**. Tier D VM performance (not code quality), sells: no.

### 154. Zenn takyone — Copilot CLI model-cost Pareto [P2]
- Re-fetch: curl 200 (213,538 B).
- Title verbatim: "Copilot CLI モデル別コスパ比較 (2026 年 6 月版) — SWE-bench × Pareto frontier"
- Verdict: **CONFIRMED**. Tier F single-scaffold model track from vendor figures, sells: no.

### 155. Zenn soichiyo — OpenCode Go vs Fireworks speed [P2]
- Re-fetch: curl 200 (97,614 B).
- Results verbatim (JP): "同じDeepSeekでも、終わるまでの時間に約3.7倍の差" [~3.7x time difference same DeepSeek] / "Fireworks Ultra-fast 35.5秒 29.1〜56.2秒 / Fireworks 標準 63.4秒..." (medians, 5 runs each, DeepSeek V4.1 Flash 1214 via opencode small CLI task).
- Verdict: **CONFIRMED**. Tier F provider speed in fixed harness, sells: no.

### 156. Zenn takkuhiro — TB2.1 offline-verifier audit Harbor oracle [P2]
- Re-fetch: curl 200 (168,234 B).
- Results verbatim (JP): "Terminal-Bench 2.1（89タスク）を対象に、コンテナのネットワークを遮断して全タスクを回しました" [ran all 89 TB2.1 tasks with network blocked] / "エージェントにはLLMを使わず、Harborの oracle agent で回しています" [no LLM, Harbor oracle agent] / "oracleは solution/solve.sh （人間が書いた模範解答）をそのまま実行し" Condition A/B table present in page (85/89 vs 0/89 per inventory — JP table in fetched text; headline design CONFIRMED).
- Verdict: **CONFIRMED**. Tier F infrastructure audit single oracle harness, sells: no.

### 157. HarnessTax arXiv:2612.05657 [P3, known]
- Re-fetch: HF papers API 200 + arXiv abs 200.
- Results verbatim: "With Claude Fable 5 on Terminal-Bench 4.0, for example, Claude Code costs $2.1\\times$ as much as Pi, with no statistically detectable gap in success rate."
- Verdict: **CONFIRMED (known)**. P3 check passed. Tier A, sells: no.

### 158. Orbi Pi-vs-OMP zh micro-test [P3, known]
- Re-fetch: curl https://orbi.build/zh/blog/pi-vs-oh-my-pi/ 200 (44,712 B).
- Results verbatim (ZH): "同一模型、同一任务，omp 用的 token 是 Pi 的 3.9 倍，算上缓存、按 DeepSeek 标价只贵 1.2 倍。" [same model/task, omp tokens 3.9x Pi, with cache at DeepSeek pricing only 1.2x] / "Pi vs omp（Oh My Pi）：同一模型，无人值守实测"
- Verdict: **CONFIRMED (known)**. Tier A/D micro-test, sells: no (Orbi builds on Pi — flag subject affiliation).

### 159. Qiita Next-Survive — pricing measured comparison reusing preamble [P3]
- Re-fetch: curl 200 (165,917 B).
- Results verbatim (JP): "Claude Code は、こちらのプロンプトが届く前に約33,000トークンを送信しています。 ... 比較対象の OpenCode は約7,000トークン。" / table "Claude Code のプリアンブル 約33,000トークン（OpenCode は約7,000）"
- Verdict: **CONFIRMED**. Tier D re-use of preamble figures (not new runs) as inventoried, sells: no.

### 160. YouTube ZCODER — Pi vs OpenCode vs Oh My Pi [P3, known]
- Re-fetch: oEmbed 200. Title verbatim: "Pi vs OpenCode vs Oh My Pi: Same Model, Who Wins?" (author ZCODER). Inventoried description quote NOT in oEmbed.
- Verdict: **CONFIRMED (existence/title, known)**; body numbers unverified. Tier A video-only, sells: no.
