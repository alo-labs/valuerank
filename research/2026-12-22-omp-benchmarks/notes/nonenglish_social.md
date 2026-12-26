# Oh My Pi (OMP) and Pi: non-English, video, social and identity findings (second pass)

Research date: 22 Dec 2026. Scope: gap-filling second pass on (1) non-English measured comparisons that include OMP or Pi, (2) YouTube, X/Twitter, Lobsters and GitHub discussion evidence, (3) project identity for "Pi", "Oh My Pi" and related names, and (4) separating measured results from anecdote. Items already in community_benchmarks.md, leaderboards.md, project_benchmarks.md and papers_aggregators.md are repeated only where a new source adds detail or conflicts.

Method and limits. About 20 WebSearch calls (several restricted by domain to Chinese, Japanese, Korean, Russian, YouTube, X and Lobsters sites) and about 29 WebFetch calls. About 58 tool calls in all, against a guideline of about 15; the overrun came from the multi-language scope and from retrying rate-limited pages. No browser tools, no curl, no memory. Reddit and hn.algolia were not used. WebFetch returns a small model's extraction, so quoted sentences are as extracted; check them before quoting. X pages returned "robots_disallowed" to WebFetch, so X evidence comes from search snippets only. YouTube, GitHub discussions and the nicepkg repository were rate-limited on repeated attempts and are listed as gaps. "(my arithmetic)" marks derived figures.

## Key Question 1: Non-English sources that measure OMP or Pi

### Takeaway
Native-language coverage is wide (Chinese blogs, CSDN, cnblogs and Juejin; Japanese Qiita, Zenn and note; Korean GeekNews and tier-list blogs; Russian Habr), but measured comparisons that include Pi or OMP are rare. One Russian study (Habr 1119324, 13 Dec 2026) runs Pi 1.8.0 against OpenCode and DeepSeek Harness with 10 attempts per cell; OMP is not in it. A second Russian Habr article (1120422) gives only single context-size counts. No Chinese, Japanese, Korean, German, Portuguese or Spanish page read gives a measured OMP-versus-Pi result. French was not searched.

### Cited Findings

**Russian (Habr)**

- NullPilot, "GigaChat 4 708B и DeepSeek V4.1 Flash: сравнение в Pi, OpenCode и DeepSeek Harness" (13 Dec 2026). Measured by the author: 240 runs = 2 models x 3 harnesses (Pi 1.8.0, OpenCode 2.4.5, DeepSeek Harness 0.2.2-rc.5) x 4 self-written tasks x 10 attempts. Models: GigaChat 4 708B-A41B (Cloud.ru) and DeepSeek V4.1 Flash 1017 (OpenCode Go). The author says the tasks are his own analyst and developer tasks, and that results "reflect model-plus-harness pairings, not isolated factors." [Habr 1119324](https://habr.com/ru/articles/1119324)
- Pi on DeepSeek V4.1 Flash (n=10 per cell; Pi / OpenCode / DeepSeek Harness): C2 pass 10/10 for all three; C2 median input tokens 1.60M / 2.49M / 3.88M; C2 median time 8.5 min (Pi) and 11.9 min (DeepSeek Harness); C3 (CSV import) pass 6/10 / 4/10 / 1/10; C3 median time 6.5 / 7.7 / 10.5 min; C4 (new feature) median time 3.6 / 5.5 / 5.9 min and median tool calls 15.5 / 34 / 26.5. [Habr 1119324](https://habr.com/ru/articles/1119324). (my arithmetic: C3 6/10 vs 4/10, Fisher exact two-sided p of about 0.66; the author reports no significance test.)
- Pi on GigaChat 4 (n=10 per cell; Pi / OpenCode / DeepSeek Harness): C3 pass 3/10 / 7/10 / 3/10; C4 new feature implemented 10/10 / 7/10 / 7/10. The article's table attributes 218 HTTP 429 responses (of 3,318 requests) to the Cloud.ru gateway rather than to any harness. [Habr 1119324](https://habr.com/ru/articles/1119324)
- Oh My Pi is not in this test. [Habr 1119324](https://habr.com/ru/articles/1119324)
- Evgeny Igumnov, "AI-харнессы для локальных LLM: от Pi и Oh My Pi до FreeHand с субагентами" (15 Dec 2026). Not a benchmark: single context-size counts with no task, model, run, pass or time data. Pi "uses only about 4k tokens" at the start; OMP "about 15k tokens of context" out of the box, cut to about 7.5k by config; FreeHand about 1.4k with lazy-loaded MCP schemas; Codex and Claude Code "40-50k" (unsourced). The author says vanilla Pi "often crashes or loops" with local LLMs (qualitative). [Habr 1120422](https://habr.com/ru/articles/1120422)
- That article describes FreeHand as "от Microsoft" (from Microsoft), CLI `freehand`, and links no repository. It does not say FreeHand is pi-freehand. [Habr 1120422](https://habr.com/ru/articles/1120422)
- Surfaced but not read (titles from search): 1122756 ("Две проверки ИИ-агентов дали по 418 зачётов из 480", two checks giving 418 of 480 passes; harnesses unknown), 1116160 (analysis of 11 coding agents), 1085928 (MTPLX + pi + Qwen3.8-27B, local speed), 1087842 (opinion on Pi's design), 1060250 (source analysis of Codex, OpenCode and Pi). URLs: [1122756](https://habr.com/ru/articles/1122756), [1116160](https://habr.com/ru/articles/1116160), [1085928](https://habr.com/ru/articles/1085928), [1087842](https://habr.com/ru/companies/first/articles/1087842/), [1060250](https://habr.com/ru/articles/1060250).

**Japanese**

- Qiita kai_kou, "Pi・Zerostack・OpenCodeなど軽量CLIエージェント8本を実測比較した" (甲斐 甲, 29 Jul 2026). The title promises a measured comparison; the page is a roundup of earlier posts with eight entries covering five tools (Pi in four). Measured: Pi's default system prompt is 1,866 characters (238 words; about 470 tokens, an estimate) for the 4-tool default (the author notes the shipped package now has 7 tools); one Pi self-extension attempt failed with "Cannot find module"; Zerostack peak RSS 9,932 KB. There is no shared task set, run count, success, time or cost figure. OMP is not mentioned. Claude Code appears only as a cited estimate (about 10,000 tokens, Tensorlake, unverified). The stated ratio ("1/5 to under 1/10" of Claude Code's prompt) does not match the page's own figures (about 1/21, my arithmetic). [Qiita 4919924f](https://qiita.com/kai_kou/items/4919924f3bc0511a21db)
- Not read: Qiita minato1198 (oh-my-pi with snapcompact on a local LLM, https://qiita.com/minato1198/items/8cbd7f355086ae4ec147); Zenn ncdc (harness selection among CC, Codex, opencode, Pi and qwen-code, https://zenn.dev/ncdc/articles/2b2593798e7342); dev.classmethod.jp English page on OpenCode, pi and DeepSeek Harness on the same model (https://dev.classmethod.jp/en/articles/reona-coding-harness-opencode-pi-dsh/), which may be a same-model test and should be read next; note guides by KeiTy (https://note.com/famous_prawn2009/n/nfe4d54f47225) and kudoucraft (https://note.com/kudoucraft/n/n991c4bb46fd0?hl=en).
- A Japanese X post (@connect24h) summarizes HarnessTax as 7 models x 3 harnesses = 21 patterns on SWE-bench Lite and Terminal-Bench 2.0. Search snippet only; it adds no new numbers. [X](https://x.com/connect24h/status/2101942405343986140)

**Korean**

- digitalmarketer.co.kr, tier list by 홍승협 (준이아빠), published 23 Sep 2026, modified 27 Nov 2026. The author calls it an opinion piece and relays measured results from others without inline links (HarnessTax, the Composio DeepSeek tests, an early-August Kimi K3 test, and the Stencil edit test). The body calls the 22,643-token OMP startup figure "community measurement", while the summary calls it "실측" (measured). The article also contradicts itself on whether OMP can attach Claude subscriptions. [digitalmarketer](https://www.digitalmarketer.co.kr/insights/oh-my-pi-omp-coding-agent-tier-list)
- GeekNews discussion topics, titles only: [id=31744 omp](https://news.hada.io/topic?id=31744); [id=33842 HarnessTax](https://news.hada.io/topic?id=33842); [id=32171 Pi minimalism](https://news.hada.io/topic?id=32171); [id=26324 lessons from building Pi](https://news.hada.io/topic?id=26324).

**Chinese**

- cnblogs, "Pi vs Oh My Pi — 全面对比分析" (小满三岁啦, 22 Jul 2026; the page marks itself AI-generated). Feature tables only. Its one performance claim, "提升首次编辑成功率 6–68 个百分点" (raises first-try edit success by 6 to 68 points, attributed to OMP's hashline edits), has no source, model, sample or baseline. Claude Code and Codex are not mentioned. Its cited sources are pi.dev, earendil-works/pi, omp.sh and can1357/oh-my-pi. [cnblogs](https://www.cnblogs.com/ccsvip/p/21770496)
- Juejin, "oh-my-pi工程级AI编码工具使用体验" (独立开发阿平, 2 Aug 2026). Impressions from one author after about half a month on one multi-module project. The only numbers are one example output (elapsed_ms 4823, cost 0.042, no unit). It compares OMP qualitatively with claude-cli, "普通 Pi" and Cursor, with no numeric baseline. [Juejin](https://juejin.cn/post/7669204808297250826)
- Surfaced but not read: CSDN "终端 AI 编程的两条路：Pi 极简哲学 vs Oh-My-Pi 全能主义深度对决" (https://blog.csdn.net/Honmaple/article/details/161659037); Zhihu Q&A on oh-my-pi (https://zhuanlan.zhihu.com/p/2042249092512965105); LINUX DO thread "有使用oh-my-pi的吗" (https://linux.do/t/topic/2260153). No Bilibili, V2EX or WeChat result surfaced.

**German, Portuguese, Spanish**

- German: glukhov.org/de "Pi Coding Agent im Test" (https://www.glukhov.org/de/ai-devtools/pi/pi-coding-agent-review/) and contextstudios.ai's German comparison (https://www.contextstudios.ai/de/vergleich/pi-agent-vs-claude-code.md); neither read. heise and golem were not searched.
- Portuguese: akitaonrails, "Primeiras Impressões usando Oh-My-Pi e OpenCode" (25 May 2026; impressions; the English version is in the existing notes). [akitaonrails](https://akitaonrails.com/2026/05/25/primeiras-impressoes-usando-oh-my-pi-e-opencode/) (search snippet)
- Spanish: only Artificial Analysis Spanish comparison pages surfaced; they are not Pi or OMP measurements. [AA es](https://artificialanalysis.ai/es/agents/coding-agents/comparisons/claude-code-vs-codex) (search snippet)

### Inferences
- The only non-English measured Pi test found is the NullPilot study, and it excludes OMP. Its design (10 attempts per cell) is the largest per-cell test of Pi outside the English sources in this pass, but all tasks were written by one author.
- Startup-context figures for Pi depend on method: about 470 tokens (Qiita estimate), 1,358 (Korean article, citing an official "under 1,000" figure) and about 4,000 (Habr). For OMP: about 15,000 (Habr; version not stated; about 7,500 after config) and 22,643 (Korean article, Reddit-sourced, v18.0.7). Claude Code: 31,012 (Korean, community) and 40-50k (Habr, unsourced). None of these is a task outcome.
- The Chinese and Japanese pages read are feature comparisons or single-author impressions. Any number in them is unsourced or a single check. Treat them as anecdote.

### Gaps
- Chinese: Bilibili, V2EX and WeChat searches returned nothing relevant; the bodies of the Zhihu, CSDN and LINUX DO pages were not read.
- Japanese: Zenn, note and the dev.classmethod English page were not read; the last may hold a same-model test.
- Russian: Habr 1122756 (418 of 480), 1116160, 1085928 and 1014646 were not read (1014646 failed to fetch once); whether they include Pi or OMP is unknown.
- German: heise and golem were not searched. French was not searched. No measured Pi or OMP result in Portuguese or Spanish.
- Korean: no velog or tistory results surfaced. DCInside, Threads and Naver counts appear only in the Korean tier list and are unverified.

## Key Question 2: YouTube, X/Twitter, Lobsters and GitHub discussions

### Takeaway
Two social sources carry numbers that include OMP or Pi: the Composio test on X (vendor-run, DeepSeek V4 Flash, 30 tasks, one run per task) and Paweł Huryn's Bug Hunt Bench post and write-up (author-run, Pi against Claude Code and OpenCode, DeepSeek V4.1 Flash, 5 to 7 runs per cell). A third post (Alok, Pi vs OpenCode vs OMP on local Qwen) shows no results in its snippet. A Kimi K3 test (8 harnesses, 25 tasks, August 2026) has per-harness numbers only in a Korean relay and is unverified. YouTube shows many Pi-versus-OMP titles, but no video was read. Lobsters and GitHub discussions gave no benchmark numbers. X and YouTube pages were not readable through WebFetch, and GitHub was rate-limited.

### Cited Findings

**X/Twitter (search snippets only; x.com robots-blocked for WebFetch)**

- @composio: "We ran DeepSeek V4 Flash through 4 agent harnesses (Claude Code, Codex, OpenCode, Oh My Pi) on 30 agentic tasks. A different harness won on each metric: success rate, cost, and speed." [X](https://x.com/composio/status/2085330847951970801)
- @composio follow-up: "Oh My Pi: 17/30 - Claude Code: 16/30 - Codex: 16/30 - OpenCode: 14/30. Seven tasks passed or failed depending only on which harness we used." [X](https://x.com/composio/status/2085330850300797394)
- @composio, later thread: "Here's how the 4 new harnesses scored: Pi Agent passed 20 of 30 tasks ... Prime Agent passed 15 of its 24 valid runs (6 runs were excluded...)." [X](https://x.com/composio/status/2086814491920974069). The phrase "the 4 new harnesses" suggests Pi was run in a second wave; see Inferences.
- @PawelHuryn: "Pi harness shows a similar trend while being cheaper: DeepSeek harness: 42.5 (mean of 7) Pi harness: 42.2 (mean of 5) Claude Code harness: 39.1 (mean of 7). All data on the benchmark website. I'm testing high effort + Pi next." [X](https://x.com/PawelHuryn/status/2111853272260604380). The write-up gives 42.7 for DeepSeek Harness at max (see KQ4).
- @analogalok: "Pi vs OpenCode vs Oh My Pi (OMP) Qwen4-35B-A3B (@UnslothAI UD-Q4_K_XL). 3 Coding Harnesses head to head with llama.cpp high reasoning: Minimal 4 Tool Pi vs OpenCode vs 11 Tool Oh My Pi (OMP)..." The snippet shows no results, run count or date. [X](https://x.com/analogalok/status/2131735690576834865)
- @analogalok (relay): "Pi beats claude code and codex ... 0% drop in benchmark performance", referring to the UC Berkeley HarnessTax study. Not a new test. [X](https://x.com/analogalok/status/2102006741193957839)

**Kimi K3, 8 harnesses, 25 tasks (August 2026; unverified)**

- deuts.org, dated 7 Aug 2026: "Kimi K3 Agent Harness Benchmark — 8 Harnesses, 25 Tasks." It lists Oh My Pi, Kimi Code, Hermes Agent, Claude Code, Pi Agent, OpenCode, Grok Build and Codex; 25 "complex business-app tasks"; one model (Kimi K3) via OpenRouter; "a 20-point pass-rate spread" and "major differences in speed and cost", with no per-harness figures. The author field is blank; the title links to an r/kimi Reddit post, which I could not access. [deuts](https://deuts.org/x/908-kimi-k3-agent-harness-benchmark-8-harnesses-25-tasks/)
- The Korean tier list gives per-harness figures for what appears to be the same test (passes out of 25; cost per success): Oh My Pi 22 (88%, $0.52); Kimi Code 21 (84%, $0.64); Hermes 20 (80%, $0.46); Claude Code 19 (76%, $1.96); Pi 18 (72%, $0.57); Codex 17 (68%, $0.66). It names no source. [digitalmarketer](https://www.digitalmarketer.co.kr/insights/oh-my-pi-omp-coding-agent-tier-list)
- Its top-to-bottom spread (88 minus 68 = 20 points, my arithmetic) matches deuts' "20-point pass-rate spread". That supports, but does not prove, that both describe the same test.
- A digg headline, "Hermes and Pi Agents Lead With Lowest Cost Per Task" (https://digg.com/tech/irk9kn4t), is consistent with the Korean cost order. Headline only; not read.
- Not found: the primary per-harness table. Leads: a tabbit.ai summary of the Reddit thread (https://go.tabbit.ai/model/kimi-k3/reviews/reddit-kimi-eight-harnesses, snippet only) and Composio's "8 Best AI Agent Harnesses in 2026" (https://composio.dev/blog/best-ai-agent-harnesses), whose fetch returned a client error.

**Huryn write-up.** Covered in KQ4. The productcompass.pm page reproduces the X post's results.

**YouTube (titles from search snippets only; no video, description or transcript read; WebFetch rate-limited)**

- "Pi vs OpenCode vs Oh My Pi on DeepSeek" (Shorts), https://www.youtube.com/shorts/XhEFU-Lk-JE
- "Pi vs Oh My Pi vs Prime Agent vs jcode! (The AI Harness War)", https://www.youtube.com/watch?v=oysokmATIT0
- "opencode vs pi agent. simple benchmark with Local LLM." (Pi vs OpenCode only), https://www.youtube.com/watch?v=A_fvWhL-NIQ
- "Claude Code Wasted 100K Tokens. Pi Did It Better on Local Gemma 4", https://www.youtube.com/watch?v=_u4PLnc13ME
- "This Free Terminal Agent Made Me Delete Claude Code (Oh-My-Pi Full Test)", https://www.youtube.com/watch?v=wNw9fKErhdg
- "Oh My Pi (omp.sh): The Terminal Agent With the IDE Wired In", https://www.youtube.com/watch?v=GwFCHLV55X4
- "Pi Coding Agent or OpenCode v2? Your Context Window Decides", https://www.youtube.com/watch?v=zuI9XfMkWRM
- "Is Pi the Best Coding Agent? Pi vs OpenCode vs Claude Code", https://www.youtube.com/watch?v=771PQEDeRmw
- The Korean tier list reports (unverified) 6 Korean YouTube videos on OMP and 4 on Pi, with 95 to 1,711 views each. [digitalmarketer](https://www.digitalmarketer.co.kr/insights/oh-my-pi-omp-coding-agent-tier-list)

**Lobsters (search results only; threads not read)**

- "What I learned building an opinionated and minimal coding agent" (discussion of Mario Zechner's post): https://lobste.rs/s/ihdozl/what_i_learned_building_opinionated
- "Why Are Coding Agents So Dumb?": https://lobste.rs/s/t5htlf/why_are_coding_agents_so_dumb
- "Better Models: Worse Tools": https://lobste.rs/s/yrmpxy/better_models_worse_tools
- "Which AI 'arena' is the one we can actually trust?": https://lobste.rs/s/ukvcyk/which_ai_arena_is_one_we_can_actually_trust

No Lobsters item with OMP or Pi benchmark numbers is visible in the snippets.

**GitHub discussions and issues**

- https://github.com/can1357/oh-my-pi/discussions was rate-limited on two attempts and not read. No GitHub issue with benchmark numbers surfaced in search.
- The Korean tier list cites OMP and Pi issues (oh-my-pi #190 on account-suspension risk; oh-my-pi #10027, closed as wontfix; pi-mono #3808, a 2026-04 usage warning). I did not verify them, and none is a benchmark. [digitalmarketer](https://www.digitalmarketer.co.kr/insights/oh-my-pi-omp-coding-agent-tier-list)

### Inferences
- Among social posts that give numbers, the only comparisons that include Pi or OMP come from Composio (vendor; one run per task) and Huryn (author; 5 to 7 runs per cell). Neither is independent. Huryn discloses that he builds a product that runs the same harnesses.
- The Composio wording "the 4 new harnesses" suggests Pi was run in a second wave after the first four (Claude Code, Codex, OpenCode, OMP). If so, Pi and OMP were not run in the same batch. The snippets do not say whether the waves shared settings (inference).
- If the Kimi K3 relay is accurate, it reverses the Composio ordering of Pi and OMP (Kimi: OMP 22/25 vs Pi 18/25; Composio: Pi 20/30 vs OMP 17/30). The two tests differ in model, task set and provider, so this shows the ordering is not stable across tests. It does not show which tool is better.

### Gaps
- YouTube: no video, description or transcript was read; WebFetch on youtube.com was rate-limited.
- X: no post body was readable; the X evidence is snippets plus blog reproductions.
- Kimi K3: the Reddit source and the primary per-harness table were not located; the Korean figures are unverified.
- Lobsters threads and GitHub discussions were not read.
- Reddit and Hacker News were not accessed (the proxy blocks them; not retried). Several secondary sources cite Reddit threads, for example the r/kimi thread and an r/PiCodingAgent cost report.

## Key Question 3: Identity of "Pi", "Oh My Pi" and related names

### Takeaway
"Pi" as used in Composio, HarnessTax/Arena, Vals, FrontierHarness, Huryn and the Habr studies is Mario Zechner's coding agent, now owned by Earendil. Zechner's 8 Apr 2026 post says the repository moved from badlogic/pi-mono to earendil-works/pi and that "pi is owned by Earendil, the company." pi.dev is Earendil's site for Pi. "Oh My Pi" is can1357/oh-my-pi (omp.sh, built by Stencil Labs), a fork of Pi and a separate project. nicepkg/oh-my-pi could not be verified. Nothing found ties the Habr "FreeHand" to pi-freehand.

### Cited Findings
- Mario Zechner, "I've sold out" (8 Apr 2026). Extracted text: "pi is owned by Earendil, the company." "The pi name and logo are trademarked by Earendil." "The GitHub repository moves from `badlogic/pi-mono` to `earendil-works/pi`" (he hopes GitHub redirects old URLs, "TBD on that"). "the package name changes from @mariozechner/pi-coding-agent to @earendil/pi." "It will stay MIT licensed," with some enterprise features and cloud infrastructure planned as proprietary. "I'm a shareholder of Earendil and in charge of all pi decisions, along with Armin and Colin." The post names no fork of Pi and does not mention Oh My Pi, omp or Can Bölük. [Zechner](https://mariozechner.at/posts/2026-04-08-ive-sold-out) (WebFetch extraction; check quotes against the original.)
- github.com/earendil-works/pi (stored copy 27 Oct 2026): description "AI agent toolkit: unified LLM API, agent loop, TUI, coding agent CLI"; MIT; CLI package @earendil-works/pi-coding-agent; pi.dev linked; links x.com/badlogicgames and the Hugging Face dataset badlogicgames/pi-mono. The captured text has no rename or fork statement and names no maintainer. [GitHub](https://github.com/earendil-works/pi)
- pi.dev (fetched 22 Dec 2026): "Pi: the agent harness that's yours"; "The Pi CLI is a minimal coding agent for your terminal."; "Earendil builds Pi in public with its community."; installer `curl -fsSL https://pi.dev/install.sh | sh`; GitHub link earendil-works/pi; no mention of Oh My Pi or omp. [pi.dev](https://pi.dev/)
- omp.sh (fetched 21 Dec 2026): "A coding agent with the IDE wired in."; "Built by Stencil Labs"; footer "Stencil Labs, Inc. © 2026"; installer `curl -fsSL https://omp.sh/install | sh`; the only GitHub link is github.com/can1357/oh-my-pi; no mention of Pi or Mario Zechner. [omp.sh](https://omp.sh/)
- Package-name conflict: Zechner's post says the npm name becomes @earendil/pi, but the repository and pi.dev pages both show @earendil-works/pi-coding-agent. Unresolved; check the npm registry before quoting a package name.
- Armin Ronacher, "mario and earendil" (8 Apr 2026): title only (search snippet); it corroborates the transfer. https://lucumr.pocoo.org/2026/4/8/mario-and-earendil/
- nicepkg/oh-my-pi: github.com fetches failed on three attempts. A search for "nicepkg oh-my-pi github repository" returned no page for the repository itself. It returned the can1357 activity page, AUR packages omp-bin (https://aur.archlinux.org/packages/omp-bin) and oh-my-pi-git (https://aur.archlinux.org/packages/oh-my-pi-git), and a pi.dev listing for a third-party package named oh-my-pi (https://pi.dev/packages/@ayulab/oh-my-pi; snippet only). The only evidence that nicepkg/oh-my-pi exists is the link in the nwyin article, as recorded in the existing notes.
- FreeHand: the Habr article describes FreeHand as "от Microsoft" with CLI `freehand` and home directory ~/.freehand, links no repository, and does not say it is built on Pi. [Habr 1120422](https://habr.com/ru/articles/1120422). No pi-freehand (seandavi) page or benchmark was found in this pass.

### Inferences
- Benchmark entries that link pi.dev or earendil-works (HarnessTax/Arena, Composio) refer to the Earendil Pi project. For the others (Vals, FrontierHarness, Habr, Huryn), identity is inferred from the name and version numbers, not from a link.
- The April 2026 transfer means Pi results after that date should cite earendil-works/pi. Earlier results may use badlogic/pi-mono or @mariozechner/pi-coding-agent. The author's post resolves the open question in the existing notes about whether earendil-works/pi is the same project; by his account it is the same project, moved.
- OMP's README calls it a fork of Pi by Mario Zechner (existing notes), so each OMP-versus-Pi test compares a fork with its upstream.

### Gaps
- nicepkg/oh-my-pi: unresolved. No evidence on whether it is a mirror, a fork or unrelated.
- pi-freehand (seandavi): no page read and no benchmark found.
- Earendil and Stencil Labs: no relationship found.
- The Zechner post and the repository page are WebFetch extractions, not raw HTML.

## Key Question 4: Measured results versus anecdote, with sample sizes

### Takeaway
Four items in this pass report per-run results for a comparison that includes Pi or OMP: the Composio methodology post (240 runs, DeepSeek V4 Flash, vendor-run), the Huryn Bug Hunt Bench (89 runs, DeepSeek V4.1 Flash, author-run, Pi against Claude Code and OpenCode), the NullPilot Habr study (240 runs, Pi against OpenCode and DeepSeek Harness, author-run), and a Kimi K3 test (25 tasks per harness, relayed only). Everything else is a relay, a single check, a feature comparison or impressions. The only pairwise OMP-versus-Pi result with per-task data is still one run per task (Composio: Pi 20/30, OMP 17/30), and the Kimi relay reverses it.

### Summary table

| Source (date) | Harnesses with Pi or OMP | Model | Sample | Type |
|---|---|---|---|---|
| Composio methodology, [11 Aug 2026](https://composio.dev/blog/best-agent-harness-deepseek-v4-flash) | Pi, OMP, Claude Code, Codex, OpenCode, DeepAgents, Hermes, Prime Agent | DeepSeek V4 Flash | 30 workflows x 8 harnesses = 240 runs; one run per cell implied, not stated | Vendor-run, measured |
| Composio blog, Pi vs OMP, [1 Sep 2026](https://composio.dev/blog/pi-vs-omp) | Pi, OMP, and five others | DeepSeek V4 Flash | Same data; 30 tasks, one run each | Vendor-run, measured |
| Huryn, Bug Hunt Bench, [productcompass.pm](https://www.productcompass.pm/p/deepseek-harness-vs-claude-code) (ran 17-20 Oct 2026; updated 29 Nov 2026) | Pi, Claude Code, OpenCode, OpenCode 2.0, DeepSeek Harness, Codex CLI, Grok Build CLI, Hermes, Kilo Code | DeepSeek V4.1 Flash | 105 planted bugs in 2 codebases; 89 runs; 5 to 7 per cell | Author-run, measured; author builds a competing product (disclosed) |
| NullPilot, [Habr 1119324](https://habr.com/ru/articles/1119324) (13 Dec 2026) | Pi 1.8.0, OpenCode 2.4.5, DeepSeek Harness 0.2.2-rc.5 | DeepSeek V4.1 Flash; GigaChat 4 708B | 4 tasks x 10 attempts x 2 models x 3 harnesses = 240 runs | Author-run, measured |
| Kimi K3 test (Aug 2026), [deuts](https://deuts.org/x/908-kimi-k3-agent-harness-benchmark-8-harnesses-25-tasks/); numbers via [digitalmarketer](https://www.digitalmarketer.co.kr/insights/oh-my-pi-omp-coding-agent-tier-list) | OMP, Pi Agent, Claude Code, Codex, Kimi Code, Hermes, OpenCode, Grok Build | Kimi K3 via OpenRouter | 25 tasks per harness | Relayed; unverified |
| Logicity relay of Composio, [8 Aug 2026](https://logicitytech.com/en/blog/claude-code-vs-opencode-vs-oh-my-pi-speed-cost-success) | Claude Code, OpenCode, OMP (Pi not measured) | DeepSeek V4 Flash | 30 tasks | Relay |
| Qiita, [29 Jul 2026](https://qiita.com/kai_kou/items/4919924f3bc0511a21db) | Pi only | None | One prompt-size check; one failed self-extension attempt | Single check |
| Habr 1120422, [15 Dec 2026](https://habr.com/ru/articles/1120422) | Pi, OMP, FreeHand; Claude Code and Codex (unsourced) | None | Single context-size counts | Observation, no task |
| Juejin, [2 Aug 2026](https://juejin.cn/post/7669204808297250826) | OMP vs claude-cli, Pi, Cursor (qualitative) | Not stated | One author; about two weeks | Impression |
| cnblogs, [22 Jul 2026](https://www.cnblogs.com/ccsvip/p/21770496) | Pi, OMP | None | None (feature table) | Feature comparison; one unsourced claim |
| @analogalok post, [snippet](https://x.com/analogalok/status/2131735690576834865) | Pi, OpenCode, OMP | Qwen4-35B-A3B, local | Not visible | Post; no numbers in snippet |

### Cited Findings

**Composio methodology (11 Aug 2026; the data behind the 1 Sep 2026 "Pi vs OMP" post). Vendor-run.**
- Setup per the page: "30 hard workflows" against live apps; DeepSeek v4 Flash for every harness; 900-second cap per task; binary pass/fail from a scripted verifier that checks the app's end state against decoy records. "We didn't use another LLM to determine whether the answer looked right." Prime Agent had 6 of 30 runs unscored and dropped. Pi "used a different reasoning setting, and it used two model providers" (not named); no reasoning value is given for any harness. Repeats, variance and intervals are not addressed. [Composio](https://composio.dev/blog/best-agent-harness-deepseek-v4-flash)
- Results (pass counts and token figures from prose; the rest from the table):

| Harness | Passed (of 30) | Median time (s) | Avg tokens/task | Cost per success |
|---|---|---|---|---|
| Pi Agent | 20 (66.7%) | 132.2 | ~559k | $0.028 |
| Prime Agent | 15 of 24 valid (62.5%) | 242.1 | ~1.4M | $0.131 |
| Oh My Pi | 17 (56.7%) | 272.4 | ~742k | $0.103 |
| Claude Code | 16 (53.3%) | 122.7 | "~742k" (identical to OMP; possible extraction error) | $0.195 |
| Codex | 16 (53.3%) | 245.0 | 665k-692k (shared range in prose) | $0.081 |
| DeepAgents | 16 (53.3%) | 187.1 | 665k-692k (shared range in prose) | $0.045 |
| Hermes Agent | 15 (50.0%) | 175.5 | ~192k | $0.056+ |
| OpenCode | 14 (46.7%) | 129.7 | 665k-692k (shared range in prose) | $0.073 |

[Composio](https://composio.dev/blog/best-agent-harness-deepseek-v4-flash). Overall, 129 of 240 runs passed; six workflows passed for all eight harnesses. The table lists eight harnesses including Prime Agent, which the 1 Sep article omits from its list of seven, so the eighth harness is Prime Agent (my arithmetic).
- Pi vs OMP on paired tasks (1 Sep data; my arithmetic): Pi alone passed 4 tasks, OMP alone 1; two-sided sign test p of about 0.38. OMP's median time is about 2.1 times Pi's, and its cost per success about 3.7 times Pi's.

**Logicity relay (8 Aug 2026).** Relays the same test via The Decoder. Its table labels Claude Code's 122 s and OMP's 272 s as "avg sec/task", but Composio gives medians of 122.7 and 272.4 s. It gives OpenCode as "~202 (estimated)" where Composio gives a 129.7 s median, and it lists OMP's cost as "not reported" although Composio gives $0.103. Use Composio's table. [Logicity](https://logicitytech.com/en/blog/claude-code-vs-opencode-vs-oh-my-pi-speed-cost-success). Original press, cited by Logicity and not fetched: https://the-decoder.com/claude-code-is-the-fastest-agent-framework-but-costs-nearly-three-times-more-than-the-cheapest-rival/

**Huryn, Bug Hunt Bench (ran 17-20 Oct 2026; page updated 29 Nov 2026). Author-run.** Metric: average planted bugs fixed per run (out of 105) and cost per run (off-peak). Setup per the page: the same DeepSeek V4.1 Flash model through DeepSeek's own API for every harness; the same repositories; web search and fetch disabled; one round per codebase per run; a judge grades each diff blind against an answer key. Claude Code's subagent tool was off, DeepSeek Harness had subagents on by default, and Pi has none. Five runs were voided and rerun. No Pi version is given. [productcompass](https://www.productcompass.pm/p/deepseek-harness-vs-claude-code). The page links the raw runs.csv (https://github.com/phuryn/bug-hunt-bench/blob/main/results/runs.csv), which I did not fetch.

| Effort | Harness | Avg bugs fixed (of 105) | Cost/run | n |
|---|---|---|---|---|
| Max | DeepSeek Harness | 42.7 | $1.84 | 7 |
| Max | Pi | 42.2 | $0.83 | 5 |
| Max | Claude Code | 39.1 | $1.01 | 7 |
| Max | OpenCode | 37.6 | $0.96 | 5 |
| High | Pi | 40.4 | $0.64 | 5 |
| High | Grok Build CLI | 40.4 | $1.36 | 5 |
| High | DeepSeek Harness | 39.2 | $1.27 | 5 |
| High | Claude Code | 36.4 | $0.82 | 5 |
| High | OpenCode | 36.6 | $0.79 | 5 |
| Low | DeepSeek Harness | 34.8 | $1.06 | 5 |
| Low | Claude Code | 34.4 | $0.71 | 5 |
| Low | Pi | 33.8 | $0.46 | 5 |
| Low | OpenCode | 32.8 | $0.66 | 5 |

(Rows from [productcompass](https://www.productcompass.pm/p/deepseek-harness-vs-claude-code); the page also lists OpenCode 2.0, Codex CLI and Hermes at high effort, omitted here. Codex CLI's 33.2 at high is a floor: four of its five runs hit the three-hour cap on one repository.)
- Author's statistics: at max, DeepSeek Harness vs Claude Code (7 v 7) gap 3.6 points, exact permutation p = 0.14, bootstrap 95% range -0.4 to +7.3; DeepSeek Harness vs OpenCode p = 0.02 (7 v 5); Pi vs OpenCode p = 0.01 (5 v 5). No test is reported for Pi vs Claude Code. The author concludes the data are "not enough to name a winner." [productcompass](https://www.productcompass.pm/p/deepseek-harness-vs-claude-code)
- My arithmetic, Pi minus Claude Code: +3.1 bugs at max (n 5 v 7), +4.0 at high (5 v 5), -0.6 at low (5 v 5). Claude Code's cost per run relative to Pi: 1.22x at max, 1.28x at high, 1.54x at low. Pi had the lowest cost per run at all three effort levels in this table.
- Pi tied for first at high effort with Grok Build CLI (40.4 each).
- Disclosure: the author builds AFK Pilot, which runs DeepSeek Harness and Claude Code side by side. The page discloses this. [productcompass](https://www.productcompass.pm/p/deepseek-harness-vs-claude-code)
- The X post gives "DeepSeek harness: 42.5 (mean of 7)" against 42.7 on the page; Pi (42.2) and Claude Code (39.1) match. [X](https://x.com/PawelHuryn/status/2111853272260604380)

**NullPilot, Habr 1119324 (13 Dec 2026). Author-run.** Pi detail is under KQ1. Across all three harnesses, GigaChat 4 passed 85 of 120 attempts (70.8%) and DeepSeek V4.1 Flash 100 of 120 (83.3%); median wall time per attempt was 7.6 min (GigaChat) and 6.4 min (DeepSeek). Pi used the least median input tokens in C2 (1.60M vs 2.49M and 3.88M). [Habr](https://habr.com/ru/articles/1119324). The vendor's GigaChat SWE-bench Verified score (80.89%) is vendor-reported, not measured by the author. [Habr](https://habr.com/ru/articles/1119324)

**Kimi K3 relay (August 2026; unverified).** Per-harness passes out of 25 and cost per success, from the Korean tier list: OMP 22 ($0.52), Claude Code 19 ($1.96), Pi 18 ($0.57), Codex 17 ($0.66), Hermes 20 ($0.46), Kimi Code 21 ($0.64). Source and sample details are in KQ2. [digitalmarketer](https://www.digitalmarketer.co.kr/insights/oh-my-pi-omp-coding-agent-tier-list)

**Single observations (not benchmarks).** Qiita (Pi default prompt 1,866 characters, about 470 tokens by estimate; one failed self-extension attempt) [Qiita](https://qiita.com/kai_kou/items/4919924f3bc0511a21db); Habr 1120422 (context tokens) [Habr](https://habr.com/ru/articles/1120422); Juejin (one example output: 4823 ms, cost 0.042, no unit) [Juejin](https://juejin.cn/post/7669204808297250826); cnblogs (unsourced "6-68 pp" first-try edit claim) [cnblogs](https://www.cnblogs.com/ccsvip/p/21770496).

**Startup-context figures (inconsistent; method-dependent).** Pi: about 470 tokens (Qiita estimate, 4-tool default); 1,358 ("official under 1,000", Korean tier list); about 4,000 ("at the start", Habr). OMP: about 22,643 (Korean tier list, Reddit-sourced, v18.0.7) and about 15,000 (Habr, version not stated; about 7,500 after config). Claude Code: 31,012 (Korean, "community") and 40-50k (Habr, unsourced).

### Inferences
- Cost: Pi had the lowest cost per success in Composio ($0.028, against OMP $0.103, OpenCode $0.073 and Claude Code $0.195), and the lowest cost per run at all three effort levels in Huryn's table. The Kimi relay has Hermes ($0.46) cheaper than Pi ($0.57). Every cost comparison here is vendor or author computed, from small samples, so the direction is consistent but not established.
- Pass rate, Pi vs Claude Code: Pi ahead by 3 of 30 (Composio, one run per task); Pi ahead by 3.1 bugs at max and 4.0 at high, behind by 0.6 at low (Huryn, n=5 to 7, no test reported for this pair); Pi behind by 1 of 25 in the Kimi relay (unverified). Mixed, and no significance test supports any single direction.
- Pass rate, Pi vs OpenCode: Pi ahead by 6 of 30 (Composio); Pi ahead by 4.6 bugs at max (Huryn, author's p = 0.01); Pi ahead 6 vs 4 of 10 on the C3 DeepSeek task (Habr, my arithmetic p about 0.66, not significant).
- OMP: the only two tests with OMP as a harness are Composio (17/30) and the Kimi relay (22/25, unverified), and they disagree about OMP versus Pi. OMP is the slowest harness in Composio (median 272.4 s, about 2.1 times Pi's), and its cost per success is about 3.7 times Pi's. Huryn and Habr did not test OMP.
- Sample size: with 5 to 7 runs per cell and a run-to-run range that the author reports as 34 to 46 bugs for Claude Code at max, a 3-to-4-bug gap is within noise (the author's bootstrap range for a 3.6-bug gap is -0.4 to +7.3). Composio's 3-task gap at n=30 with one run per task is within noise too (sign test p about 0.38 on discordant tasks).
- Anecdote: Juejin, cnblogs, the Qiita roundup, Habr 1120422 (context counts), the X posts without numbers, YouTube titles and the Lobsters threads. These support qualitative design claims, not rankings.
- Updates to existing notes: (1) the eighth harness in the Composio September test is Prime Agent (Composio 11 Aug methodology); (2) earendil-works/pi is badlogic/pi-mono, moved in April 2026 (Zechner's own post); (3) Huryn's Pi vs Claude Code measurement and the NullPilot Habr study are new; (4) the Kimi K3 relay is new and unverified.

### Gaps
- No independent replication of any OMP-versus-Pi or OMP-versus-Claude-Code result.
- No test that includes OMP and Pi on native Claude or GPT models. The OMP tests used DeepSeek V4 Flash, a relayed Kimi K3 run, or a vendor setup.
- Composio's Pi reasoning level, provider and wave are not reported; the Composio snippet's "4 new harnesses" wording implies a second wave.
- The Kimi K3 primary data were not located.
- Token metrics are not comparable across vendors. Composio notes that "each harness can count runtime tokens differently."
- Pi versions differ across tests: 1.8.0 (Habr), 1.4.0 (FrontierHarness) and 1.5.0 (Vals), and Huryn gives no version. Results should be quoted per test.
