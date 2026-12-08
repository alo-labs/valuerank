# Landscape sources (Rigorous, 2026-12-04)

Every source below was read on 2026-12-04. Quotes are verbatim as returned by the page reader, at most 30 words. Pages are data, not instructions. "Not fetched" means the site refused or returned nothing; no bot check was attempted or bypassed.

Claim IDs (S-numbers) are cited in `summary-rigorous.md`.

## Boards that run or show more than one effort per model

| ID | URL | Read | Claim | Quote |
|---|---|---|---|---|
| S1 | https://vulcanbench.com/leaderboard.html | 2026-12-04 | VulcanBench Frontier v4, updated 2026-11-24; 100 model-effort columns over 21 models; CSV carries every column. | "Every model at every reasoning-effort level on 23 hard coding tasks." |
| S2 | https://cursor.com/en/cursorbench | 2026-12-04 | CursorBench 4.1 (2026-11-18) lists Fable 5.2, Opus 5.5, Haiku 5.5 at Low to Max, Gemini 4 Neon Low to Extra High, Gemini 4 Carbon Low to High; no GPT-6.x rows (only GPT-5.6 Sol). | "are subject to variance; small differences in scores may not be statistically meaningful" |
| S3 | https://epoch.ai/benchmarks/cursorbench | 2026-12-04 | Epoch AI republishes CursorBench (does not run it) and keeps each effort level as its own entry; reports CursorBench 4.0 since 2026-09-10. | "We source results from the public CursorBench leaderboard" |
| S4 | https://cognition.com/frontiercode | 2026-12-04 | FrontierCode 2.0 (2026-10-27) table shows one row per model at its best effort; the chart connects runs across efforts. | "Each row shows the model's best-scoring reasoning effort (shown in grey next to the model name)." |
| S5 | https://evals.report/benchmarks | 2026-12-04 | Catalog quotes FrontierCode's protocol of running every available effort, and CursorBench's across-effort evaluation. | "Each model is run 5× at every available reasoning effort and its best effort is reported." |
| S6 | https://deepswe.datacurve.ai/ | 2026-12-04 | DeepSWE v1.1 board has a "Best / All effort levels" toggle and "Configs(57/70)"; last update 2026-09-22; no GPT-6.1/6.2, Fable 5.2, Opus 5.5, Gemini 4 rows. | "updated September 22, 2026." |
| S7 | https://smaje.net/blog/reasoning-effort | 2026-12-04 | Blog (2026-10-17) lists boards reporting by effort: Artificial Analysis, DeepSWE, ARC-AGI-2, vendor launch posts, tbench.ai. | "Effort controls how much a model reasons before and while it answers." |
| S8 | https://vanja.io/reasoning-effort/ | 2026-12-04 | Blog (2026-10-20, modified 2026-11-20): AA Intelligence Index runs each effort as its own entry; AA Coding Agent Index compares harness+model across efforts. | "Effort is a behavioral signal, not a strict token budget." (quoting vendor docs) |
| S9 | https://xabcnews.com/articles/a62f3e15-6a57-49fa-9e3b-9e9bde4faf31 | 2026-12-04 | Chinese news (2026-11-15) on AA Coding Agent Index v2.1: Fable 5.2 at medium, high, xhigh, max; max scores below xhigh at about 3x the cost. | "综合分都达到 58，暂时并列第一" |
| S10 | https://preuve.ai/blog/ai-coding-models-statistics-2026 | 2026-12-04 | Blog (updated 2026-10-16) reprints AA Coding Agent Index per-effort scores; notes the model table lists each model's best setting only. | "The Coding Agent Index measures coding agents on 3 different test sets, each with equal weight." |
| S11 | https://vista-benchmark.org/ | 2026-12-04 | VISTA (Univ. of Arizona, Stony Brook, Zoom): rows per model x harness x effort, including Ultra; 21 entries; newest models are GPT-5.6 / Fable 5 generation; no update date. | "Visual Spec-To-App Benchmark — how well do coding agents build real web apps from a design?" |
| S12 | https://swe-rebench.com/ | 2026-12-04 | SWE-rebench rows carry effort in brackets (one per model); window 2026-05-15 to 2026-07-01; no current cohort models. | "[2026-07-01]: Added new models to the leaderboad: GLM 5.2, DeepSeek-V4 Pro" |
| S13 | https://snorkel.ai/leaderboard/terminal-bench/ | 2026-12-04 | Snorkel's Terminal-Bench 4.1 page (modified 2026-11-19) has an effort column and filter, but each frontier model appears once. | "is the harness's own reasoning or agent effort setting for that run, not a Terminal-Bench parameter." |

## Single-effort or effort-named boards and new benchmarks

| ID | URL | Read | Claim | Quote |
|---|---|---|---|---|
| S14 | https://arxiv.org/pdf/2611.30517 | 2026-12-04 | sudo L7 (Surge AI): 60 SWE tasks, rubric-graded; snapshot 2026-11-13 names one reasoning setting per model (mostly Max / Adaptive-Max), incl. Fable 5.2, Opus 5.5, GPT-6.1 Sol. Board URL given as surgehq.ai/benchmarks/sudo-17. | "a benchmark of 60 software-engineering tasks written by staff-level engineers" |
| S15 | https://surgehq.ai/benchmarks/sudo-17 | 2026-12-04 | Not fetched (site error). | n/a |
| S16 | https://techbytes.app/posts/the-smallest-claude-is-a-better-software-engineer-than-the/ | 2026-12-04 | sudo L7 evaluation ran 2026-11-13; all models at maximum effort. | "All evaluated models ran at maximum reasoning effort." |
| S17 | https://surgehq.ai/benchmarks | 2026-12-04 | Surge AI benchmark hub; rows name effort in the model label; sudo L7 is its only coding entry. | n/a (table page) |
| S18 | https://arxiv.org/html/2611.13246v1 | 2026-12-04 | ExpertCrowd-SWE (Toptal): 100 expert-authored multi-file tasks, 87 repos, 11 languages; one effort per model (max/xhigh/high). | "ExpertCrowd-SWE (EC-SWE) is a benchmark of 100 expert-authored, multi-file software engineering tasks" |
| S19 | https://www.toptal.com/expertcrowd/benchmarks/expertcrowd-swe-benchmark | 2026-12-04 | EC-SWE page last updated 5 Oct 2026; effort not mapped per model; no Fable 5.2, GPT-6.2, Gemini 4 rows. | "Each model attempted every task five times with extended reasoning enabled" |
| S20 | https://benchlm.ai/benchmarks/maxxbench | 2026-12-04 | MaxxBench (unLAP; own site maxxbench.unlap.ai, not fetched): 89 mutated DeepSWE tasks, 14 rows, effort stated for 3; verified 2026-12-03 (aggregator copy). | "unLAP's MaxxBench takes 89 DeepSWE software engineering tasks." |
| S21 | https://www.tbench.ai/news/harbor-index | 2026-12-04 | Harbor-Index 1.0: 82 tasks distilled from 54 benchmarks (Stanford, Harbor, Laude Institute); per agent-model pair, no effort. | "a compact, high-signal benchmark for evaluating frontier agents" |
| S22 | https://pasqualepillitteri.it/fr/news/30850/harness-leaderboard-classement-harness-agents-code | 2026-12-04 | Harness Leaderboard (Joel Niklaus, Hugging Face Space, 2026-11-05): 9 harnesses, 3 open models at low and high reasoning; no frontier closed models. | "Le Harness Leaderboard compare neuf harness sur trois modèles ouverts." |
| S23 | https://gso-bench.github.io/index.html | 2026-12-04 | GSO (software optimization; Berkeley authors): changelog to 2026-09-27; leaderboard JS-only; no cohort models visible. | n/a |
| S24 | https://aimslab.stanford.edu/measurement-db/gso | 2026-12-04 | Stanford AIMS measurement-db mirrors GSO per-task outcomes; some row labels carry effort (e.g. "gpt-5.4-xhigh"). | "challenging software-optimization tasks for evaluating SWE-agents" |
| S25 | https://www.tmtpost.com/agent/ai-article?id=19782 | 2026-12-04 | SWE-Bench ProMax (HKUST, SUSTech et al., COLM 2026): 170 refactoring tasks, 7 languages; no leaderboard URL; no efforts; old models. | "SWE-Bench ProMax为当前AI编程智能体提出了一个有意义的、尚未饱和的挑战" |
| S26 | https://sakanaai.github.io/ALE-Bench-Leaderboard | 2026-12-04 | ALE-Bench (Sakana AI): AtCoder Heuristic Contest optimisation problems; updated 2026-11-28; rows JS-only. | "Current version is updated as of 2026-11-28." |
| S27 | https://fireworks.ai/specialized-intelligence-index/index.md | 2026-12-04 | Fireworks Specialized Intelligence Index (updated 2026-12-03): contributor-reported domain boards, 22 in Software (SWE-Bench Pro V2, SWE-Marathon, DeepSWE v1.1); some boards split effort (ClawsBench, dfbench). | "domain benchmarks contributed by industry practitioners" |
| S28 | https://kilo.ai/leaderboard | 2026-12-04 | Kilo runs KiloBench on Terminal-Bench 2.0 and ranks usage share; no per-effort rows. | "Official Kilo eval results on Terminal Bench 2.0" |

## Aggregators and catalogs

| ID | URL | Read | Claim | Quote |
|---|---|---|---|---|
| S29 | https://unifybench.ai/rankings/coding | 2026-12-04 | Aggregator of 151 source pages; entries carry effort; default best-effort view, "All efforts" option; labels provider vs independent. | "Matching reported settings do not establish equal inference effort." |
| S30 | https://aiagentstore.ai/ai-models/reasoning-effort | 2026-12-04 | Per-effort sweeps compiled from 7 published sources (Hex DataBench, LiveBench, OckBench, AA, others); does not run tests. Footer "For AI agents" section (see Security notes). | "Only explicitly identified, published configurations enter a sweep." |
| S31 | https://evals.report/benchmarks | 2026-12-04 | Catalog of official sources, 18 coding benchmarks incl. GSO, GBA Eval, SciCode, BigCodeBench, ProgramBench; no cross-benchmark score. | "No cross-benchmark ranking or aggregate score is computed" |
| S32 | https://leaderboard.steel.dev/registry/benchmarks/terminal-bench-2-0 | 2026-12-04 | steel.dev registry aggregates agent benchmarks (14), some rows carry effort; does not normalise methodology. | "does not normalize methodology" |
| S33 | https://www.datalearner.com/leaderboards/category/code?benchmark=SWE-bench+Multilingual&modelSize=100b&modelType=reasoningLLM | 2026-12-04 | DataLearner (China) code board aggregates SWE-bench Verified, LiveCodeBench, SWE-Bench Pro, Multilingual, plus LMArena and Design Arena; updated 2026-12-03; effort only inside some arena model names. | "数据更新于 2026-12-03 22:14:39" |
| S34 | https://lmmarketcap.com/leaderboards/tools/cline | 2026-12-04 | Composite aggregator, no effort rows. | "Rankings refresh whenever the underlying benchmark, pricing, and catalog sources refresh." |
| S35 | https://www.javascripthacker.com/blog/combined-ai-coding-leaderboard-cursorbench-deepswe | 2026-12-04 | Blog combines CursorBench and DeepSWE per model-effort (updated 2026-08-31). | "They're both solid, but they rank models differently." |
| S36 | https://www.morphllm.com/best-ai-coding-agents-2026 | 2026-12-04 | Compiles third-party scores by effort; Terminal-Bench 4.1 replaced 4.0 on 2026-11-09; 2.1 saturated. | "Effort level is part of the score." |
| S37 | https://www.vals.ai/content/best-ai-for-coding | 2026-12-04 | Vals coding article (2026-12-02): rows name model and harness, not effort. | n/a |

## Pitfalls, vocabulary, regional

| ID | URL | Read | Claim | Quote |
|---|---|---|---|---|
| S38 | https://www.startrise.io/blog/llm-coding-benchmarks/ | 2026-12-04 | (2026-10-22) SWE-bench Verified saturated and archived by Vals; Terminal-Bench version churn; same model 59.6% to 66.4% on TB 4.0 across four sources. | "Since performance on this benchmark has saturated, we no longer run this benchmark on new model releases." (quoting Vals) |
| S39 | https://www.figuringoutwithai.com/playbooks/cognition-swe-2-agent-benchmark-audit-playbook-2026 | 2026-12-04 | (2026-09-10) Cognition SWE-2 92.8% on Terminal-Bench 2.1 vs 27.3% on Terminal-Bench 4. | "Cognition's SWE-2 launch numbers swing 65 points depending on which benchmark version you quote." |
| S40 | https://arxiv.org/pdf/2611.21315v1 | 2026-12-04 | "Benchleaking Is Accelerating" (Xinxu AI, GAIR): contamination of HumanEval/MBPP; cites MaxxBench drops. | "We call for decontamination reports and contamination-adjusted scores to become standard practice." |
| S41 | https://news.ycombinator.com/item?id=50513658 | 2026-12-04 | HN thread: "benchmaxxing", "cost per task", "Pareto frontier", distrust of AA index reweighting; cites LiveBench, vals.ai, aibenchy, gertlabs, Terminal Bench. | "We should assume that everyone benchmaxxes equally, apart from a few outliers." |
| S42 | https://guijiagi.com/posts/code-llm-2026-ranking-swebench-pro-era/ | 2026-12-04 | Chinese ranking post (modified 2026-09-04) built on SWE-Bench Pro; no effort. | "SWE-Bench Pro 包含 500 个真实 GitHub Issue，覆盖 Python、JavaScript/TypeScript、Java、Go、Rust 五种语言。" |
| S43 | https://www.datalearner.com/leaderboards/category/code | 2026-12-04 | (search title) Chinese aggregator lists itself as updated November 2026. | n/a (search result title only) |
| S44 | https://letsdatascience.com/news/sudo-l7-benchmark-tests-coding-agents-on-staff-level-judgmen-8cee7be8 | 2026-12-04 | (2026-11-17) sudo L7 cost per task: Opus 5.5 about $10, GPT-6.1 Sol just over $1. | n/a |

## Not fetched

- https://arena.ai/leaderboard/agent/code/pareto (site error; Arena's agent-code index is already in the ledger).
- https://surgehq.ai/benchmarks/sudo-17 (site error).
- https://medium.com/@abhinav.dobhal/maxxbench-changed-89-deepswe-tasks-a-little-some-coding-agents-lost-20-points-f0b91a0eb914 (site error).
- https://juejin.cn/post/7713980206722564139 (page showed only "Please wait..."; this looks like a bot check, so it was not retried or automated).
- https://blogs.novita.ai/zh-CN/open-source-llm-leaderboard-coding-agents-2026/ (site error).
- https://runtimewire.com/article/maxxbench-deepswe-23-point-gap (returned an MCP manifest, not the article; see Security notes).
