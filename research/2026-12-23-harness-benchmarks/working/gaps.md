# Gaps — Advisor leads and could-not-open leads that no lane covers or that remain unread (MERGE lane)

Definitions: **COVERED** = a lane file has an entry (or explicit disposition) for the lead, so it is in inventory.md (or its E/X list). **UNCOVERED / UNREAD** = listed here one line each with URL + last error, for a follow-up lane (D9). A lead marked covered-but-unread (capture-only numbers, JS shell, guessed slug) stays in inventory.md with low confidence AND is repeated here if its primary was never opened — MERGE lists it in both places so VERIFY/D9 can find it. Errors quoted exactly as lanes printed them.

## A. Advisor leads (ADVISOR.md §2) — disposition per lead

### Lists to mine first
- zeredy879/awesome-agent-harness-benchmarks catalog.json — COVERED (d8-github.md catalog block; absorbed as source list, repos entered individually). Count conflict 115 vs 117 in inventory Conflicts.
- ai-boost/awesome-harness-engineering README grep bench — COVERED (d8-github.md).
- ktwu01/benchmark-radar — COVERED (d8-github.md Tier-E catalog note; not a benchmark, not counted).
- RyanAlberts/best-of-Agent-Harnesses — COVERED (d8-github.md; re-report traced to known HF Harness Leaderboard).
- HF papers search `coding+agent+harness` — COVERED as method (d2-papers.md/d2-papers-b.md).

### Boards and arenas -> D1
- sigmabench.com — COVERED, primary opened (d1-boards-b.md; tier B). Live ranking gated — see §B.
- prarena.ai — COVERED (d1-boards.md PR Arena; tier C).
- voratiq.com "665 runs · 26 agents" — COVERED (d1-boards-b.md; tier B).
- insights.logicstar.ai "Agents in the Wild" — COVERED (d1-boards-b.md; tier C).
- skillsbench.ai (27 agent–model configurations) — COVERED (d1-boards.md SkillsBench; tier B).
- nextjs.org/evals — COVERED (d1-boards-b.md; tier B).
- swe-arena-swe-agent-arena.hf.space — COVERED (d1-boards-b.md API rows; tier B). Standings very thin (win rate 1 at mid Elo) — VERIFY priority 1.
- homm3arena.com/report — COVERED (d1-boards-b.md HoMM3 Arena; tier B, scope-unclear note).
- swtbench.com — COVERED (d1-boards-b.md SWT-Bench; tier B).
- dpaia.dev (JetBrains arena) — COVERED but task size unread: scoreboard in JS bundle (d1-boards-b.md); "Task set/size: not stated in fetched JS snippets … do not infer."
- liveswebench.ai — COVERED (d1-boards-b.md JS CSV; tier A; exact N low confidence).
- index.openhands.dev — COVERED as F/scope-unclear negative (d1-boards.md lead + d1-boards-b.md retry + d5-social-b.md capture adv-03: single OpenHands SDK, models compared). Rows JS/Gradio unread via curl — see §B.
- gosuevals.com "Each model-agent combination undergoes 5 runs" — COVERED, comparison confirmed (d1-boards-b.md Gosu Evals; tier B with A slices; scoring changed Jun vs Jul–Oct — do not merge months).
- stet.sh — COVERED (d1-boards-b.md Stet board 24 tasks; d5-social.md 56-task Reddit run — two runs, conflict-noted).
- programbench.com — COVERED as single-harness known-negative (d1-boards-b.md ProgramBench; tier B entry closes Advisor lead; no separate agent track found).
- codeclash.ai — COVERED as models-only (d1-boards.md + d1-boards-b.md CodeClash; d2-papers-b.md CodeClash paper arXiv:2511.00839 tier B). No harness column.
- HF Space `red-hat-emerging-technologies/coding-agent-leaderboard` — COVERED, comparison confirmed (d1-boards.md + d1-boards-b.md; tier B).
- Harness Arena `Ondemand-OSS/harness-arena` (blind pairwise) — COVERED as Tier E platform (d1-boards-b.md + d8-github.md E-list duplication merged in inventory as E). No published Elo numbers retrieved; live site JS shell.
- HF dataset `harborframework/terminal-bench-2-leaderboard` — COVERED (d1-boards-b.md Harbor submissions dataset; tier B).
- designarena.ai → intelligence.ai agent arena `?arena=agents` — COVERED as capture-only lead (d1-boards-b.md DesignArena; d7-dimensions.md). Curl 403; capture adv-05 rendered only landing page, no arena table. UNREAD primary — see §B/§D.

### Papers -> D2 (all Advisor arXiv leads)
- 2607.22585 Scaffold Effect — COVERED (d2-papers.md + d2-papers-b.md update; tier A, merged).
- 2610.04433 What Does a Harness Buy? — COVERED (d2-papers-b.md; tier A; HF-v1 vs v3 conflict).
- 2612.02442 Freehand — COVERED (d2-papers-b.md + d5-social.md + d8-github.md microsoft/FreeHand; tier A, merged).
- 2608.08654 MCP vs CLI — COVERED (d2-papers-b.md; tier A/D boundary counted A; Zenodo 21851991).
- 2611.41619 Model or Scaffold? — COVERED (d2-papers.md + d2-papers-b.md update; merged with 2609.17394 block — inventory keeps two entries; see lane block 155 which covers both ids).
- 2609.17394 Coding Agents Have Converged — COVERED (d2-papers.md + d2-papers-b.md update).
- 2606.12344 Claw-SWE-Bench — COVERED (d2-papers-b.md; tier A; HF-404 recovered via OpenAlex/arXiv).
- 2612.02506 MergeReady-Bench — COVERED (d2-papers-b.md + d7-dimensions.md; merged).
- 2611.14952 JoyFrontBench — COVERED (d2-papers-b.md; HF 404 recovered via OpenAlex W7226028469).
- 2612.13254 Spec2Repo — COVERED (d2-papers-b.md).
- 2611.20882 Accelerate Bench — COVERED (d2-papers-b.md).
- 2605.27922 Harness-Bench paper — COVERED (d2-papers.md + d2-papers-b.md + d6-nonenglish-b.md Qihoo360 + d8-github.md; merged tier A).
- Tier F pair 2608.26218 (two configurations of one harness) — COVERED (d2-papers.md + d2-papers-b.md + d5-social.md Lewis; tier F).
- Tier F 2609.20804 — COVERED (d2-papers.md An Empirical Study of Harness Design; tier F).
- **[seen] 2607.20911 WorkBuddy Bench — COVERED, opened (d2-papers-b.md Tencent WorkBuddy Bench).**
- **[seen] 2608.00267 LoopsBench — COVERED, opened (d2-papers-b.md).**
- **[seen] 2612.33685 (Diluted, Not Removed) — COVERED, opened (d2-papers-b.md; tier D).**

### Security, quality and PR studies -> D7
- 2610.07639 HarnessSecurity-Bench (2,500 trials, GLM-5.2 fixed) — COVERED (d7-dimensions-b.md; tier A).
- 2611.27112 Markdown Is Not a Firewall (four CLIs) — COVERED (d2-papers.md + d7-dimensions-b.md; tier A, merged).
- 2607.13085 pentesting (Codex, OpenCode, Pi) — COVERED (d2-papers.md Baselines + d7-dimensions-b.md; tier A, merged).
- AIDev family 2602.08915 / 2609.17598 / 2612.17282 + datasets hao-li/AIDev, hao-li/AIDev-7.6M — COVERED as ONE entry (d7-dimensions-b.md + d2-papers.md sub-papers 100–110; tier C). HF papers-by-ID 404s recovered via arXiv abs (see §B).
- endorlabs.com/research/ai-code-security-benchmark (200 tasks) — COVERED (d3-vendors.md + d7-dimensions.md Endor Agent Security League; tier B). Companion Fable-5 post covered separately (tier A slice).
- greptile.com/benchmarks — COVERED (d7-dimensions-b.md Greptile; tier B).
- aimultiple.com/ai-code-review-tools — COVERED (d7-dimensions-b.md RevEval/AIMultiple review; tier B).
- Martian codereview.withmartian.com (needs browser) — COVERED via repo/board-copy (d7-dimensions-b.md + d5-social-b.md adv-06; tier B). Dashboard itself JS-only unread via curl — see §B.

### Vendors -> D3
- surgehq.ai/blog/benchmarking-coding-agent-harnesses — COVERED (d3-vendors-b.md + d4-community.md + d5-social.md Surge; tier F — one CLI, harness setups; date conflict).
- octomind.run/blog/coding-agent-benchmark-real-prs — COVERED (d3-vendors-b.md + d4-community.md + d8-github.md Muvon/octobench; tier B blog pair / repo GOLD tier A sub-rounds — inventory keeps one Octomind entry with both; VERIFY to split GOLD columns if needed).
- testdino.com/blog/harness-overhead-benchmark (11 agents) — COVERED (five lane blocks merged; tier D).
- aictrl.dev/blog/headless-coding-agent-cli-benchmark — COVERED (d3-vendors-b.md; tier D).
- aimultiple.com/agentic-cli and /ai-coding-benchmark — COVERED (d1-boards-b.md + d3-vendors-b.md; tier A CLI slice; one run two pages).
- render.com/blog/ai-coding-agents-benchmark — COVERED (d3-vendors.md + d3-vendors-b.md verified; tier B).
- endorlabs.com/learn/claude-fable-5-take-two-… — COVERED (see Endor Fable 5 above).
- huggingface.co/blog/ibm-research/cuga-harness (general agents) — COVERED as X-adjacent (d3-vendors-b.md + d4-community.md IBM CUGA; inventory X one-liner).
- databricks.com/blog/one-attempt-isnt-enough-… ("mostly model-focused") — COVERED as update-to-known (d3-vendors-b.md Databricks Try Again; tier B). Separate known Databricks multi-million-line write-up (report-final §6, charts unread there) has NO lane entry — see Known-only note in inventory; charts still unread.
- snowflake.com/en/blog/engineering/Benchmarking-coding-agents/ **[blocked, 403]** — COVERED via capture adv-08 + d2-papers-b.md/d5-social-b.md SnowPR (tier A). Curl primary still 403 — see §B (capture read, primary unread).
- benchgen.com/blog (re-reports Artificial Analysis, Harness-Bench) — COVERED as trace/do-not-count secondary (d3-vendors-b.md + d4-community-b.md + d5-social.md BenchGen; tier B secondary entry in inventory points to primaries).

### Community -> D4
- fariszr.com/benchmarks (HarnessMark: four harnesses, six models, 560 trials) — COVERED (d4-community.md HarnessMark; tier A).
- systima.ai/blog/claude-code-vs-opencode-token-overhead — COVERED (d4-community.md Systima; tier D) + d5-social-b.md trace note. Quality-section pass rates not extracted (d4 (a)) — §B.
- grigio.github.io/ship-harness-bench — COVERED (d4-community.md Ship + d8-github.md grigio/ship-harness-bench repo; tier B).
- alvins82.github.io/hangar-harness-model-tests — COVERED (d4-community.md Hangar + d5-social-b.md; tier B).
- thoughts.jock.pl/p/ai-coding-harness-agents-2026 (may be opinion) — COVERED as X negative (d4-community.md Jozefiak; "negative result: not a test").
- grigio.org harness posts (4+) — COVERED (d4-community.md 5-harness + DeepSeek-V4 posts; tier A).
- mattwigdahl.substack.com — COVERED (d4-community.md Wigdahl; tier B).
- danieltenner.com small test — COVERED (d4-community.md Daniel Tenner; tier B, 1-task marked).
- future-os-blog.github.io (compaction) — COVERED (d4-community.md FutureOS; tier A).
- `promptdriven/pdd` research folder (Pi vs DeepSeek Harness) — NOT COVERED, remains unread: https://github.com/promptdriven/pdd/blob/main/research/omlx-qwen38-pi-deepseek-harness-2026-08-23/README.md — last error (d4-community-b.md retry): GitHub API tree of promptdriven/pdd@main (1,154 paths) contains **no** `research/` directory; contents API `404 {"message":"Not Found",…}`. HN story 49432433 still links dead path. Treat HN claim unverified. → §B line G1.

### GitHub repositories -> D8
- reacher-z/HarnessBench — COVERED as E (d8-github.md E-list; placeholders/TBD, non-coding browser agents).
- fl4p/harness-benchmarks — COVERED (d8-github.md; tier A).
- roboco-io/coding-agent-benchmark — COVERED (d8-github.md Advisor-resolution block; tier B — pseudo-entry in inventory).
- adeotek/coding-agent-bench — COVERED (d8-github.md; tier A).
- ribauderie/HarnessAnalysis — COVERED as E (d8-github.md D-section/E-list; single harness OpenCode published).
- 123123213weqw/xharness-bench — COVERED (d8-github.md; tier A per lane heading, B line in body — inventory tiers B per explicit Tier line; conflict-of-tier recorded in entry body).
- microsoft/FreeHand — COVERED (with paper; see Freehand above).
- Muvon/octobench — COVERED (is Octomind source; see Octomind above).
- boundary-bench/boundary-bench — COVERED (d8-github.md; tier B).
- minghinmatthewlam/openbench (maybe known OpenBench: check) — COVERED, confirmed IS known OpenBench (d1-boards.md + d8-github.md; tier A, update to known).
- rajshah4/harness-benchmark — COVERED (d8-github.md; tier A).
- tufantunc/harness-benchmark — COVERED (d4-community.md + d8-github.md; tier A, GLM-5.3 × 16 on Aider Polyglot — note: Aider polyglot board itself is out-of-scope model board, but this harness sweep inside it is in scope per lane).
- linkalls/opencode-codex-harness-bench — COVERED (d8-github.md; tier A).
- AmirinNS/harness-bench — COVERED (d8-github.md; tier A).
- BlaidddDrwg/harness-bench — COVERED (d8-github.md; tier A).
- wondelai/ai-coding-harness-benchmarks — COVERED (d8-github.md Advisor block; tier F config audit — pseudo-entry).
- raphaeldelors-code/harnessbench — COVERED (d8-github.md; tier A pilot-archive caveat; fuller table unread — §B).
- nyosegawa/harness-bench — COVERED (d5-social.md HarnessBench nyosegawa tier A primary + d8-github.md E-note cross-ref; inventory counts the d5 primary entry, d8 notes no own ≥2 table beyond it).

### Social and non-English -> D5, D6 (Advisor §2 tail)
- Bluesky searchPosts working / public.api 403 — COVERED as method (d5-social.md (a)/(b)).
- lobste.rs/t/ai.json, lemmy.world search, Qiita/Zenn/GeekNews/sov2ex — COVERED as methods (d5/d6 blocks).
- Reddit JSON 403; Arctic Shift 500; PullPush — COVERED as recorded failures (d5-social.md (a) + d5-social-b.md retries; still failing — §B).
- awesome-list zh-CN/ja/ko READMEs; `narwhrl/harness-evals` partly Chinese — COVERED (d6-nonenglish-b.md narwhrl tier A; catalogs in d8).
- **[guess] Chinese vendors on WeChat/Zhihu only — UNCOVERED via curl: Zhihu API `HTTP Error 400: Bad Request`; Juejin search always count 0; CSDN JS shell; linux.do Cloudflare; WeChat link in capture q23 "No information…". See §B (D6/D6b exact errors).**

## B. Could-not-open / remains-unread leads (one line each: URL + last error)

### Boards / JS-shell / gated primaries (entry exists, primary numbers unread or partial)
- G1 promptdriven/pdd research README — https://github.com/promptdriven/pdd/blob/main/research/omlx-qwen38-pi-deepseek-harness-2026-08-23/README.md — `404 {"message":"Not Found",…}` (contents API; no research/ on main tree of 1,154 paths).
- G2 dorukardahan/benchmark-gap — https://github.com/dorukardahan/benchmark-gap — `404 https://api.github.com/repos/dorukardahan/benchmark-gap {"message":"Not Found"}` (repo absent from author's 36 public repos).
- G3 Morph Aider-vs-Claude — https://www.morphllm.com/comparisons/aider-vs-claude-code — `429` Vercel Security Checkpoint ("We're verifying your browser … Enable JavaScript to continue") after 60s retry; same for /comparisons/claude-code-vs-goose. Capture q08/q17 snippets only (inventory P10 Morph entry, low confidence).
- G4 Medium Aditya Inamdar 68%→88% — Medium URL unknown (capture q04 title only) — Medium search `200 (117 KB shell, no extractable links)` then `403 (5,273 bytes, bot wall)`. Inventory P9, unverified secondary.
- G5 DecideNavigator primary (inside aimec.io) — URL not exposed in aimec fetched text — primary not opened (108-run / 47-54 vs 33-54 figures are aimec-secondary; inventory aimec.io entry tier B, VERIFY must trace primary).
- G6 aimec.io article slug — https://aimec.io/learn/ai-coding-agent-benchmarks-cursor-vs-claude-code-vs-codex — `HTTP Error 404: Not Found` (194,587-byte error shell). Correct slug /learn/ai-coding-agent-benchmarks found in d4b (tier B secondary stands).
- G7 Builder.io primary — https://www.builder.io/blog/opencode-vs-claude-code (opened in d3b) vs Nimbalyst attribution with no outbound link — D4/D4b HN Algolia "Builder.io OpenCode Claude Code benchmark" no hit; treat Nimbalyst numbers as secondary until Builder primary quoted (inventory Builder.io entry merges both; VERIFY priority 1).
- G8 AWS Tokenomics post — https://aws.amazon.com/blogs/tokenomics-for-coding-agents-benchmark-cost-and-quality/ (and /machine-learning/ variant) — both `HTTP 404`; capture q12 "$8 vs $24 per task" snippet unopened at primary. Do not cite.
- G9 context.dev lead — https://www.context.dev/blog/codex-vs-claude-code-opencode-cursor — `HTTP 404` (capture q06 lead; not pursued).
- G10 MindStudio Harness Arena post — https://www.mindstudio.ai/blog/harness-arena-agent-comparison and /blog/harness-arena — `HTTP 404 "Page Not Found"` (capture q01; Ondemand platform covered via GitHub instead).
- G11 Simon Shine host — https://simonshine.dk/ — curl `000, 0 bytes` (d1b). D4 opened the article slug (inventory Shine entry); homepage dead.
- G12 boonkgim.com result post — "Claude Code vs Codex vs Gemini CLI vs Qwen: My Results" (capture q16) — guessed slug 404; /posts/vibe-coding/ (200) lists no such post. Unlocated.
- G13 rbaconsulting.com Droid test — slug `breaking-free-from-ai-lock-in…` (capture q13) — guessed URL 404 page (235 KB). Unlocated.
- G14 Snowflake SnowPR primary — https://www.snowflake.com/en/blog/engineering/Benchmarking-coding-agents/ — `HTTP Error 403: Forbidden` (5,463 bytes, "Just a moment... Enable JavaScript and cookies to continue"); retried twice. Numbers from capture adv-08 only (inventory SnowPR tier A, confidence capture-based).
- G15 Arena leaderboard — https://arena.ai/leaderboard/code and https://arena.ai/leaderboard/agent (also https://www.lmarena.ai/leaderboard/code) — curl `403` Cloudflare "Just a moment..."; INDEX SKIP "https://arena.ai/leaderboard Cloudflare bot check (HTTP 403); not bypassed". Capture q05 only.
- G16 DesignArena/Intelligence.ai arena — https://intelligence.ai/code/overall-agentic — curl `HTTP 404 "404 - Page Not Found"` (8,709 bytes); https://intelligence.ai/ , /?arena=agents , https://designarena.ai/ — curl `403 "Forbidden Forbidden syd1::<token>"`; INDEX adv-05 "only the creation landing page rendered; no arena table". Capture q05 numbers low-confidence only.
- G17 OpenHands Index rows — https://index.openhands.dev/home — HTTP 200 JS SPA (1,439,531 bytes); bundle grep no leaderboard rows; Gradio rows unread. φ Capture adv-03 (d5b) read as single-SDK model board.
- G18 Martian dashboard — https://codereview.withmartian.com/ — curl HTTP 200, 39,724 bytes, JS-rendered title-only; `?_rsc=1` identical shell; `/api` and `/api/benchmark` → `HTTP Error 404: Not Found`. Repo/board-copy used instead (see Martian entry).
- G19 DPAI task size — https://dpaia.dev/ HTTP 200 JS SPA shell (3,378 bytes); JS bundle gave rows but "task-set size still not retrieved" (d1b (a)).
- G20 LiveSWEBench N — https://liveswebench.ai/ JS bundle CSV rows high confidence, "exact N not in snippets fetched" (d1b). Old domains dead: https://www.liveswebench.com/ curl `000`; https://live-swe-bench.github.io/ `404`; https://livebench.github.io/liveswebench/ GitHub Pages 404.
- G21 Sigmabench live ranking — https://sigmabench.com/ homepage+methodology opened; "Public leaderboard rows are gated behind "View Sample Report"/"Book Benchmark Call" in curl text — exact current top row not retrieved" (d1b; confidence medium, ranking low).
- G22 Multi-SWE-bench standings — https://multi-swe-bench.github.io HTTP 200 992-byte JS shell; rows unread via curl (README frameworks quoted).
- G23 SWE-Agent-Arena / Qwen3.6 / AA harness table / BenchLM rows (JS) — d1 (a): "JS-rendered; curl text contains headings/components only." SWE-Agent-Arena API later gave thin Elo rows (d1b).
- G24 Systima quality pass rates — article's "ten-lane benchmark, five runs per harness" section "not extracted in this lane — numbers unseen, not inferred" (d4 (a)). Overhead numbers entered; quality numbers unread.
- G25 Factory Oct-2026 Droid 1.0 research post (primary behind articles) — not opened (d5b (a): "article summaries read instead"); https://factory.com/Articles → `HTTP 404 "Page not found | Factory ... Error These are not the droids you are looking for..."`; https://factory.com/articles/compare-completed-work (d7 guessed slug) → `HTTP 404` (18,856 bytes). Working article URLs in inventory Factory entry.
- G26 Bito guessed slug — https://bito.ai/blog/claude-code-vs-cursor-vs-codex-same-opus → `404 "Page not found - Bito"`; correct slug in inventory Bito entry (resolved, listed for completeness).
- G27 Gosuevals path — https://gosuevals.com/agents → `HTTP 404 S3 "NoSuchKey"` (correct agents.html opened).
- G28 SWE-Arena SPA route — https://swe-arena-swe-agent-arena.hf.space/leaderboard → `HTTP 404 "Error Cannot GET /leaderboard"` (data via /api/leaderboard).
- G29 harness-bench domains — https://harness-bench.ai/ and https://harness-bench.com/ — curl `000 (no response, 0 bytes)` (unchanged on retry). Content via HF Space + Qihoo360 repo instead.
- G30 K Prize — https://kprize.org/ — curl `403 CloudFront: "ERROR: The request could not be satisfied. Request blocked."` (redirecting to docsend.com on retry). No gh repo found.
- G31 METR scaffold board — https://metr.org/task-standard/ — `HTTP 404 "404 Page not found"`. No METR scaffold-comparison board URL found.
- G32 Scale Pro URL variant — https://scale.com/leaderboard/swe-bench-pro redirects-to-labs 404 in text form; working https://labs.scale.com/leaderboard/swe_bench_pro opened.
- G33 CodeClash www — https://www.codeclash.ai/ curl `000 FAIL`; apex https://codeclash.ai/ works.
- G34 Exgentic parked domain — https://www.exgentic.com/ curl `403` → atom.com parked page; canonical https://www.exgentic.ai/ entered.
- G35 Harbor Hub job tracing (Andorra C3) — https://hub.harborframework.com/api/jobs?search=andorra — `HTTP 401, body {"message":"Sign in to continue."}` (andorra.md (a)); /api/datasets?search=andorra returned Next.js shell only.
- G36 Andorra code-domain blog slugs — https://andorracode.com/blog/<slug> → `404` (7,858-byte shell) for every cross-linked slug; workaround andorralabs.com + JSON API read (resolved; listed so D9 does not retry dead host).
- G37 HF Space WAF (Andorra absence check workaround) — Harness Leaderboard Space HTML WAF `challenge.js`; absence checked via raw README instead (resolved).

### Papers / APIs (leads, not entries — do not count unless D9 opens full text)
- G38 OpenReview leads (titles only) — "ClawBenchPro: Benchmarking How Well Agent Harnesses Work" (note sYCTp3rsDS), "Harness²: Evaluating Coding-Agent Memory After a Reset" (MUAJguyvAD), "The Same Skill, a Different Harness: Tracing Where Agent Recovery Breaks" (IAB I215bk9YPA) — "Content parsing gave mostly empty titles … Could not open full papers via the search API response shape" (d2 (a)). No arXiv ids in lane; D9 to resolve via OpenReview pages directly.
- G39 GenericAgent arXiv:2604.17091 — abstract names no compared systems/numbers ("consistently outperforms leading agent systems") — not counted; verify from full text if synthesis wants it (d2b Seen block).
- G40 How Do AI Agents Waste Your Money? arXiv:2611.07238 — no named harness pair/scores in abstract ("remove 41-46% … across two distinct agent benchmarks") — D-adjacent lead, not entered.
- G41 EVOHARNESSBENCH arXiv:2609.04280 — 802 tasks/520 tools/42 skills/62 agents in abstract but no compared agent systems/scores — lead only.
- G42 llvm-harness/llvm-bench arXiv:2603.20075 — single-domain specialist, no named product-harness pair in abstract — lead only.
- G43 Vision2Web arXiv:2603.26672 — "abstracts seen via HF search snippets only (no id fetch in this lane) — no results line verified; listed as leads, not entries" (d2b Seen block; id as printed 2603.26648 — see lane).
- G44 Unified Issue Resolution arXiv:2608.09072 — snippet-only, no results line verified — lead only (d2b).
- G45 Prompt-Induced Waste arXiv:2608.01347 + Edit-Dependency arXiv:2611.29242 — entered in inventory as F leads with "no numbers in abstract" (d2b addendum); full-text numbers unread — VERIFY priority 2.
- G46 HF papers-by-ID 404s (recovered, listed for method) — `HTTP Error 404: Not Found` for 2608.08654, 2611.41619, 2609.17394, 2611.14952, 2612.33685 + neighbours (d2b (a)); OpenAlex/arXiv abs recovered all Advisor ids. AIDev ids 2602.08915/2609.17598/2612.17282 HF 404 (42-byte body) recovered via arXiv abs (d7b (a)).
- G47 Semantic Scholar 429s — `HTTP Error 429:` on citations/references for 2610.04433, 2607.22585, 2612.02442 + d2 searches (d2 (a), d2b (a)); successful neighbour sets listed in lanes. MiniMax citations "Rate-limited after four tries; unread, not empty" (report-final §7, consistent).
- G48 arXiv API 429/timeouts — `HTTP Error 429: Unknown Error` + `The read operation timed out` on export.arxiv.org queries (d2 (a)); batch queries recovered abstracts; mini-SWE-agent/Moatless standalone papers not separately fetched (d2 Gaps — D9 may fetch if synthesis needs them; SWE-bench board entry covers mini-SWE-agent view).

### Vendors / social platforms (still blocked)
- G49 Uplevel — https://www.uplevel.com/blog → `HTTP Error 403: Forbidden`; sitemap also 403 (d3 + d3b retry).
- G50 Vercel sitemap — https://vercel.com/sitemap.xml → `HTTP Error 500: Internal Server Error`.
- G51 Kilo marketing vs-pages — https://kilo.ai/kilo-code/vs/claude-code spot-checked, no numbers (d3b (b)); https://kilo.ai/blog + https://kilocode.ai/blog → `404`/`308`. No Kilo-run trial opened.
- G52 Mercor APEX — pages JS/JSON-LD shells, "no coding-harness rows extracted" (d3b (a)); adjacent professional-services board, not entered.
- G53 DX whitepaper — https://getdx.com/research/measuring-ai-code-assistants-and-agents/ → HTTP 200 landing only, "(gated whitepaper)" no numbers.
- G54 QCoda guessed slug — https://qcoda.com/blog/we-tested-every-agentic-coding-engine → `HTTP 404` (resolved to /blog/engine-model-bakeoff, opened).
- G55 Parallax 53,100-run study — guessed https://pan.parallax.kr/article/benchmark-64-percent-of-coding-agent-inference-spend → `HTTP 404`; capture q41 p2#1 snippet ("Codex CLI best-value $0.937/pass, 61.1%") primary not located, numbers not entered.
- G56 WhatLLM article — "correct WhatLLM article slug not located — lead dropped" (d5b (b); https://whatllm.org/journal 404). Bluesky/Lemmy "WhatLLM Pi vs OpenCode" queries 0.
- G57 Reddit direct — https://www.reddit.com/r/ClaudeAI/search.json?q=… → `HTTP 403` login HTML; old.reddit RSS → login page; https://old.reddit.com/r/ClaudeAI/search.rss?q=harness+benchmark&restrict_sr=1 → `HTTP 302, 0 bytes` (d5b retry). INDEX SKIP: "reddit.com (r/ClaudeAI, r/LocalLLaMA, r/ChatGPTCoding searches): the built-in browser refuses the site under access policy".
- G58 PullPush free-text — https://api.pullpush.io/reddit/search/submission/?q=… → `TimeoutError: The read operation timed out` / `curl: (28) Operation timed out after 30005 ms`; retry `HTTP 000, 0 bytes (35 s timeout)`. Author-scoped intermittent successes only.
- G59 Arctic Shift — https://arctic-shift.photon-reddit.com/api/posts/search?query=… → `HTTP 500`, body `{"data": null, "error": "Technical difficulties"}` (both lanes).
- G60 Bluesky public host — https://public.api.bsky.app/xrpc/app.bsky.feed.searchPosts → `HTTP 403 "403 Forbidden"` (workaround api.bsky.app 200; Andorra-lane retry same 403, not pursued).
- G61 Mastodon status search — https://mastodon.social/api/v2/search?q=…&type=statuses → `HTTP 200 {"accounts":[],"statuses":[],"hashtags":[],"collections":[]}` every query (4 instances). Status search without auth empty.
- G62 X mirrors — https://xcancel.com/… "XCancel service is suspended."; https://nitter.net/… "nitter.net is offline."; https://nitter.poast.dy/… `HTTP 000`. INDEX SKIP x.com/search login wall. Cline X post read only via Bluesky quotes.
- G63 Lobste.rs bot check (browser) — INDEX SKIP: "lobste.rs/search: bot-check page ("Making sure you're not a bot!"), not bypassed". Curl tag JSON works; /t/coding.json etc non-JSON (d5b). Capture q22 0+0 results consistent.
- G64 Discord/Telegram archives — https://discord.com/invite/opencode 200 member-count only; https://t.me/s/opencode aggregator channel; https://t.me/s/claudecode → contact redirect. No numbers obtained (d5 negative, inventory X-adjacent via gaps only — not an entry).
- G65 Session-Bench Reddit primary — capture q19 snippet only; HN Algolia ("Session-Bench", "session bench coding harness") no matching story/URL in d4b; GitHub primary jazzyalex/session-bench entered (tier B) — Reddit original behind wall (§G57).
- G66 Untraced Reddit/X/video snippet leads (no primary located in any lane) — "least code" 20-harness post (q19#7); main+worker 3-task harness r/AIToolsPerformance (q20#9, 9 runs/arm); Codex-reviews-Claude 91.4%→82.8% (q20#7/q11); Sonnet 4.5 68% vs 34% scaffold swing (q19 p2#2 secondary claim); r/AI_Agents Cursor+Opus 4.6 0.75 thread (q09 snippet); YouTube Tirion 5-task (q27#1 — later entered via d4b Milan entry, title conflict), Devsplainers OpenCode/Pi identical-diffs (q28#14, video claim only). Each: snippet only, primary behind Reddit/X wall or video-only; do not cite numbers.
- G67 YouTube transcripts — watch pages JS shells (~200 chars stripped); only og:title/description + uploadDate + author extracted (d4/d4b). In-video numbers for Bilibili/YouTube entries are description/meta-only — VERIFY must watch/read primary video page text, not titles alone.
- G68 Thoughtlesslabs benchmark — Bluesky post at://did:plc:7ndjxn3wn2fx2cfyqqe7e4ge/app.bsky.feed.post/3msdqzgwloj2r lists harnesses "codex/opencode/claude code/cursor/t3 - fine" with no linked results page/metrics (d5; inventory E-adjacent lead inside d5 block — no entry counted). Existence lead only.

### Non-English / other-language walls (no qualifying benchmark extracted)
- G69 Sakana /fugu/ + /code/ tables absent — https://sakana.ai/fugu/ (200, 168,552 B) and https://sakana.ai/code/ (200, 132,217 B) grep "65.7"/"64.8"/"PolyBench" empty; /ja/fugu/ + /ja/code/ `HTTP Error 404: Not Found`. RESOLVED at https://sakana.ai/sakana-code-release/ (200, 50,832 B) in d6b — listed so D9 does not re-fetch dead paths. Harness-bench.ai itself: https://www.harness-bench.ai/ → `URLError` (empty reason) via curl (d6b) despite GitHub raw dashboard 200.
- G70 Bilibili detail API — https://api.bilibili.com/x/web-interface/view?bvid=… → `HTTPError 412 Precondition Failed` (8 BV ids, both lanes); video pages 200 gzip, desc extraction no longer reproduces (ad-text desc). In-video numbers inaccessible without transcription.
- G71 Juejin — POST https://api.juejin.cn/search_api/v1/search → `{"err_no":0,…,"data":[],"count":0}` every query; web search JS shell, zero /post/ hrefs.
- G72 Habr search — https://habr.com/ru/search/?q=… JS shell `articlesList` empty; /api/v2/search → `404 {"httpCode":404,…}`; exhaustive-comparison article ID (capture q26) unresolvable via curl.
- G73 GeekNews — https://news.hada.io/api/topics?query=Claude%20Code → `{"status":false,"code":101,"message":"Login first please"}`.
- G74 TabNews — https://www.tabnews.com.br/api/v1/search → `404`; `?search=` ignored (identical newest page); /contents/search?query=… → `404 {"name":"NotFoundError",…}`; https://www.tabnews.com.br/search?q=… → `404`.
- G75 Zhihu/CSDN/linux.do/SegmentFault — Zhihu `https://www.zhihu.com/api/v4/search_v3?…` → `HTTP Error 400: Bad Request`; CSDN so.csdn.net JS shell; linux.do Cloudflare "Just a moment..."; SegmentFault curl `HTTP 000`.
- G76 Velog GraphQL — https://v2.velog.io/graphql → `URLError [Errno 61] Connection refused`; https://api.velog.io/graphql → `HTTP Error 502: Bad Gateway` (web search used).
- G77 German/French/Spanish/PT/TR/VI/ID search paths — heise JS-only (200, 604,038 B nav/footer); Golem /suche/q/… `404`; Frandroid/Clubic/Xataka `?q=` forms `404`; vc.ru search paths `404`; VnExpress `406`; Webtekno `404`; Liputan6 homepage shell. "Path guessing still failing; not evidence of absence" (d6b). Bing native queries garbage — do not repeat via curl.
- G78 Baidu guides (capture q23) — Baidu cloud `404` / developer `500` on guessed paths; snippets show selection guides, no scored table traced. lai.so paywalled post (capture q24, subscribers-only) not opened — do not bypass. Naver mombo_p `HTTP 404` (capture q25 re-statement numbers in Conflicts only).
- G79 YesWeHack lab — https://www.yeswehack.com/llm-series-summary → `HTTP Error 404: Not Found` (capture q03 slug does not resolve via curl).
- G80 Polish lead handling — polprog.pl article opened in d6b as X survey (no own run); D6 capture-q03 routing note preserved. No Polish scored run found; heise/golem/frandroid native search still needs browser lane (captures q55–q57 exist — see §D).

### GitHub / tooling leftovers
- G81 openclaw/shellbench — `gh: Not Found (HTTP 404)` (`gh api repos/openclaw/shellbench`); `gh search repos shellbench` unrelated only. Possibly renamed/private since catalog as_of 2026-09-13.
- G82 raphaeldelors-code/harnessbench fuller table — only pilot-archive head parsed; v2 site empty by design (d8 (a)).
- G83 HarnessRouter — https://harnessrouter.ai/benchmarks (linked from RyanAlberts README) — "not opened this run" (d8 (a)/(b)). No numbers seen.
- G84 levelbench-100 CLI track detail — data/leaderboard.csv excerpt shows model rows only; "6-run CLI track itself (16 checks) not isolated in CSV excerpt" (d8 (a)). Inventory F-adjacent pseudo-entry, confidence low.
- G85 locus harness-track results — CLI-adapter results separate from tool-arm tables "not extracted" (d8 (a)); tool-arm F entry counted.
- G86 aws-samples upstream repo — https://github.com/aws-samples/sample-agentic-coding-harness-benchmarks (27★) tool + abstracted Pareto only; fork aarora79 = known (inventory Known-only list). Upstream placeholders caveat quoted in d8 (a).
- G87 HangYu8123/MiHaCoBench leaderboard — README supports --run-harness, results.json per-candidate; "No published cross-harness leaderboard found" → Tier E pending (d8 (a); inventory E via d4 block).
- G88 Greplica memory blog — https://autoloops.ai/greplica/blog/benchmarking-greplica/ HTTP 200, extracted 369 chars nav shell (JS). Unread (d7 (a)). Related memory entries entered: past.dev DolphinBench (F), HF memory dataset (lead), MemoryTax (D/F).
- G89 Shuffle AI Design Arena — https://shuffle.dev/ai-design HTTP 200 (639,025 bytes) sign-in wall ("Continue with Google / Continue with GitHub"); not attempted per rules (d7 (a)).
- G90 Kodus review post — https://www.kodus.io/blog/kimi-vs-claude-code-review → `HTTP 404` (52,986-byte error page, guessed slug); capture q15 snippet retained as lead in d7 (inventory X-lead via d7 block 493 absorbed — models-inside-tool, scope unclear).
- G91 frontierSWE — "proximal's ultra-long-horizon coding benchmark with 17 tasks with a 20-hour-per-task" (capture q27 snippet) — not opened; HF search "frontierSWE ultra long horizon" returned AutoLab/UltraHorizon etc., no frontierSWE record (d7b (a)).
- G92 opentrain.ai study link — capture q29 "An Empirical Study of Harness Design for Coding Agents" (Sep 17, 2026) not opened in d7b; related arXiv:2609.32459 + 2609.00006 surfaced but "neither opened" in d7b (both now entered via d2 lanes — inventory NanoHarness + Harness Engineering anatomy; opentrain.ai page itself still unread).
- G93 LangChain Deep Agents harness-engineering post (capture q29 snippet) — "snippet only; Tier F candidate for D2/D7 — not opened in D3b" (d3b capture triage). No entry; D9 candidate.
- G94 Pillar Security buyer comparison (capture q31, 13 tools) — snippet only; "no controlled agent-security trial opened in D3b (Pillar is a lead for D7)" (d3b). No scored multi-agent test traced.
- G95 evidence-retention / CUDA / PQC leads (d7 one-liners, abstract-seen only) — arXiv:2612.22551 "Testing Context Compression for Long AI Agent Runs" (harness list unknown); arXiv:2612.06798 CUDA kernels; arXiv:2612.03088 PQCImplement-Bench — each "abstract seen only. Lead." (d7 block 495). No entries; D9 to open abstracts.
- G96 BenchAudit — https://www.benchaudit.org/ fetched 200, excluded as benchmark-integrity/model leaderboard (264 audited benchmarks), not harness comparison (d4b (a)). Recorded so others do not re-open as harness board.
- G97 Floatboat brief — HN 49256231 Chinese vendor media brief recycling percentages ("57.1×", "+23.6%" DeepSWE) without primary task data — "not entered as a benchmark" (d4 (a)). Trace to primaries if D9 pursues.
- G98 GH unauthenticated search empties — api.github.com/search returned total=None/empty on 2026-12-23 (rate_limit search 10/10, core 55/60) + `gh search code` silent empties noted in prior report; lanes switched to `gh search repos` syntax (d7 (a), d8 (b)). Method note, not a benchmark lead.

## C. Advisor leads with NO lane coverage at all (subset of §A/§B — D9 queue)

- promptdriven/pdd research folder (G1) — no entry anywhere; HN claim unverified.
- HarnessRouter same-task benchmark https://harnessrouter.ai/benchmarks (G83) — linked from RyanAlberts README, never opened.
- LangChain Deep Agents harness-engineering post via capture q29 (G93) — snippet only, never opened.
- Pillar Security 13-tool buyer comparison via capture q31 (G94) — snippet only, no scored trial traced.
- frontierSWE via capture q27 (G91) — video-listing lead only, no record opened.
- opentrain.ai page itself (G92) — link seen in capture q29, page never opened (related papers covered).
- OpenReview trio ClawBenchPro / Harness² / Same-Skill-Different-Harness (G38) — note IDs only, full papers never opened.
- GenericAgent 2604.17091 full-text check (G39), Waste-Your-Money 2611.07238 pair check (G40), EVOHARNESSBENCH 2609.04280 (G41), llvm-bench 2603.20075 (G42), Vision2Web/Unified-IR snippet-only papers (G43/G44) — abstract/snippet leads only.
- Evidence-retention 2612.22551 / CUDA 2612.06798 / PQC 2612.03088 abstracts (G95) — seen-only one-liners, never entered.
- AWS Tokenomics primary (G8), Parallax study primary (G55), WhatLLM article (G56), DecideNavigator primary (G5), Builder.io primary link (G7) — primaries unlocated; capture/secondary numbers must not be cited as verified.
- K Prize (G30), METR scaffold board (G31), Kilo vs-pages trial (G51), Mercor APEX coding rows (G52) — no board/trial opened; listed as leads only.
- Chinese WeChat/Zhihu/Juejin/CSDN scored tables (G71/G75 + capture q23 Baidu guides G78) — endpoints blocked/empty; no Chinese text-site scored comparison opened (Bilibili video descriptions only, G70).
- German/French/Spanish/Portuguese/Turkish/Vietnamese native-search benchmarks (G77) — no API entry point successfully queried; absence is not evidence (browser captures q55–q57 exist — see §D).

## D. Captures in captures/INDEX.txt cited by NO lane file

Method: exact-string search for each stem (q43, adv-01, and-01 …) across all 16 lane files. Every other capture file is cited by at least one lane (q01–q42, q44, q51–q52, q55–q57, adv-01–06/08, and-01–06 all have ≥1 citation; see inventory Source lane fields). The following have ZERO lane citations and their result leads were not entered (except where a later primary was opened via another route — none found):

- captures/q43.txt — https://www.google.com/search?q=AI+code+review+benchmark+coderabbit+greptile+copilot+cursor+bugbot (p1:9, p2:10, no wall) — uncited. Leads include codercops Copilot-vs-CodeRabbit-vs-Greptile post (21 Aug 2026 snippet). Code-review primaries Greptile/RevEval/Martian ARE entered via d7b/d5b, but q43 itself was never cited; codercops post unopened.
- captures/q45.txt — https://www.google.com/search?q=junie+vs+claude+code+benchmark (p1:8, p2:10, no wall) — uncited. No Junie-vs-rivals primary entered (JetBrains Junie Eco Mode is within-Junie F; DPAI Junie rows via adv-01). Medium "Great AI Coding Race" snippet lead unopened.
- captures/q46.txt — https://www.google.com/search?q=droid+vs+codex+vs+claude+code+terminal-bench (p1:9, p2:10, no wall) — uncited. Factory TB4 primary entered via q13/q06 routes; Agentastic.dev "How to Actually Compare AI Coding Agents" (17 Jun 2026) snippet lead unopened in any lane.
- captures/q47.txt — https://www.google.com/search?q=github+copilot+cli+vs+claude+code+benchmark (p1:9, p2:10, no wall) — uncited. No Copilot-CLI-vs-Claude-Code primary entered from this capture (ClockedCode pricing comparison snippet unopened).
- captures/q48.txt — https://www.google.com/search?q=antigravity+cli+vs+claude+code+vs+codex+benchmark (p1:7, p2:10, no wall) — uncited. MindStudio comparison snippet unopened; Antigravity rows entered only via boards/papers.
- captures/q49.txt — https://www.google.com/search?q=deepseek+harness+vs+claude+code+vs+opencode+benchmark (p1:8, p2:10, no wall) — uncited. Reddit r/AIcodingProfessionals + r/opencode blind-benchmark snippets behind wall (G57); no primary traced from q49.
- captures/q50.txt — https://www.google.com/search?q=devin+vs+jules+vs+codex+cloud+vs+cursor+agent+tested (p1:8, p2:10, no wall) — uncited. blink.new "7 Best AI Coding Agents … We tested and ranked" snippet unopened; no Devin/Jules/Codex-cloud/Cursor controlled primary entered.
- captures/q53.txt — https://www.google.com/search?q=site%3Agithub.com+harness-bench+results+claude+code+codex+opencode (p1:10, p2:0, no wall) — uncited. GitHub harness-bench repos are extensively covered via d8 gh searches, but q53's specific results (e.g. fmflurry/settings-opencode harness-manifesto) were not traced/cited.
- captures/q54.txt — https://www.google.com/search?q=site%3Asubstack.com+coding+agents+benchmark+tested (p1:10, p2:4, no wall) — uncited. Substack primaries Wigdahl/Richardson entered via d4, but q54 itself never cited; Chacko D PM-guide snippet lead unopened.

INDEX walls with no capture file (also gaps): SKIP reddit.com searches ("built-in browser refuses the site under access policy"); SKIP lobste.rs/search bot-check; SKIP x.com/search login wall; SKIP https://arena.ai/leaderboard Cloudflare 403 (adv-05 landing-only for intelligence.ai/?arena=agents&harness=standard — cited in d2b only as "adv-05" string; arena table unread). No adv-07 file exists (INDEX jumps adv-06 → adv-08); no q32–q39 files exist (INDEX jumps q31 → q40).

## E. Negative results preserved so D9 does not repeat them

- Lobste.rs: no measured ≥2-harness coding comparison found (tag JSON sweeps; capture q22 0+0). Only Goose AGENTS.md story.
- Discord/Telegram public archives: no benchmark numbers obtainable without joining/logging in (d5 probes).
- German/French/Spanish/Portuguese/Turkish/Vietnamese/Indonesian native searches via curl: no API entry point succeeded (G77); Polish PL+EN survey opened as X (no own run).
- Vendor sitemap sweeps (D3/D3b company lists in d3-vendors-b.md Company sweep block): no additional countable trial for ~30 companies on pages read; Kilo vs-pages, Amp/Sourcegraph, Zed ACP directory, Cursor (beyond CursorBench), OpenAI/Anthropic model-release single-harness tables explicitly not deep-read as harness trials.
- Databricks multi-million-line charts (known §6) and AA pair pages (known §6), Strands source spreadsheets (known §7): still unread at primary in this project; lanes cite blog/board text only.
