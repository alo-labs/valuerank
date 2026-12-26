# VERIFY round 2 — community (verify-community-2.md)

Slice: community, round-1 file verify-community.md. Read date: 2026-12-23 (this run).
Round-1 coverage (checked here, not re-verdicted): verify-community.md has 160 numbered entries covering every inventory.md entry whose Source lane file(s) include d4-community*.md, d5-social*.md, d6-nonenglish*.md or d8-github.md among the Tier A/B/C/D/F ### entries (P1=123, P2=33, P3=4), ending with a FINAL counts block (CONFIRMED 133 / CORRECTED 16 / UNREADABLE 11). Those 160 already have verdicts and are NOT repeated below.
Round-2 scope: the remaining community-slice entries in inventory.md are the Tier E short-list and Adjacent/X one-liners (not ### entries, so round 1's rule missed them). By the same lane rule (d4-community*.md, d5-social*.md, d6-nonenglish*.md, d8-github.md) there are 17 such entries: Tier E = 9, Adjacent/X = 8. All 17 had no verdict in verify-community.md (grep-verified). This file gives each of them a verdict, priority 1 first (E entries first, then X — inventory gives E/X no VERIFY PRIORITY; X entries are explicitly "not counted").
Method: bulk script work/verify-community/fetch.py fetched each primary once (curl -sL, generic User-Agent, 20s timeout, 1s pause; GitHub entries + raw README; no arXiv URLs in this slice), saved status + page text under work/verify-community/, then grepped for inventoried harness names/numbers. Hits were then read in full and verdicts assigned per prompts/VERIFY.md. Script-rendered pages were followed to their JSON/JS data endpoints (HarnessRank data/runs.js, OpenCastor JS bundle, mrexodia rating site) before any UNREADABLE call; captures/ re-checked — no new capture files beyond those listed in INDEX.txt at start of run, and no capture covers these 17 primaries except q29 (Bing result list naming harnessrank.net/neuralnoise.com — discovery only, built-in browser capture).
Verdict key: CONFIRMED / CORRECTED (old vs new with quotes) / NOT A COMPARISON / UNREADABLE (exact error) / DUPLICATE OF. For Tier E entries "CONFIRMED" means the Tier E classification itself is confirmed (tool exists, no own ≥2-agent results published); where results HAVE since appeared the verdict is CORRECTED.

### R2-1. Airine/coding-harness-benchmark (“Coding Harness Arena”) [Tier E]
- Inventory: https://github.com/Airine/coding-harness-benchmark ; Tier E claim: claude-code/codex/opencode adapters (M×N matrix, SQLite verdicts); published web/benchmark-results.json rows are imported “Official baseline” scores + Penguin “setup pending” null — no own completed cross-harness run.
- Re-fetch: curl GitHub HTML 200 (251,524 B) + raw README 200 (4,866 B) + raw web/benchmark-results.json 200 (6,248 B). How read: curl raw HTML + raw files.
- Results line check: README verbatim: "当前状态：**M1 完成**（CLI + 执行引擎 + 三个适配器，冒烟通过）" [M1 complete: CLI + engine + three adapters, smoke test passed] and matrix example "claude-code:sonnet,opus:low codex:default:low opencode:opencode/big-pickle:low". JSON verbatim rows: `"harness": "Penguin" … "score": null, "status": "scheduled"` vs `"harness": "Official baseline" … "model": "GPT-5.6 Terra" … "score": 87.4, "status": "reference"`, `"source": "Supplied Gemini comparison chart"`. No own-run ≥2-harness scored line.
- Verdict: **CONFIRMED (Tier E)** — tool + imported reference baselines only, exactly as inventoried. Publisher sells a contestant: no evidence (Penguin is a scheduled subject, not the publisher's product as far as inventoried).
- Confidence: high.

### R2-2. cli-arena (dev.to, littlepig) [Tier E]
- Inventory: https://dev.to/p12bbbb/why-most-ai-coding-cli-benchmarks-are-broken-and-how-i-built-cli-arena-to-fix-mine-2ld7 ; Tier E claim (lane body): tool announcement; motivating failure was 1 bug-fix task with mismatched tiers; “No results table in fetched text.”
- Re-fetch: curl HTML first attempt HTTP 403 (0 bytes), retry HTTP 200 (82,557 B) + DEV API JSON 200 (20,363 B, published 2026-12-07T12:49:35Z). How read: curl raw HTML + DEV API.
- Results verbatim (now present on page, absent from inventoried lane extract): "What showed up on the bundled `01-ttlcache` task" — "Flagship `high` tier comparison (2 rounds each, 6 runs total)": "Codex (`gpt-6.2-astra · high`, local macOS arm64): `45.7s` and `42.5s`, `6/6` visible, `16/16` hidden, `8–9` tool calls." / "agy (`gemini-4-carbon-high · high`, local macOS arm64): `401.1s` and `365.8s`, `6/6` visible, `16/16` hidden, `9–13` tool calls" / "Claude Code (`claude-opus-5-5 · high`, separate Linux host, reference only): `31.5s` and `35.5s`, `6/6` visible, `16/16` hidden" + caveat "all tested flagship runs scored `16/16`".
- Verdict: **CORRECTED (Tier E → small published comparison)** — old: no results table / tool only. New: page publishes a 1-task (01-ttlcache, ~115-line module, 6 visible + 16 hidden pytest cases) × 3-harness comparison (Codex / agy / Claude Code, different flagship models per harness, 2 rounds each) with all runs passing 16/16 hidden tests; only wall-time/tool-call differences separate them. This is a Tier B pairs micro-test bundled with the tool announcement, not Tier E. Same-model: no. Sells a contestant: no (cli-arena is the author's tool, not a ranked agent).
- Confidence: high.

### R2-3. HangYu8123/MiHaCoBench [Tier E]
- Inventory: https://github.com/HangYu8123/MiHaCoBench ; Tier E / scope-unclear claim: task suite + grader for others to run harnesses on; `--run-harness "claude -p …"` example; “no comparative results seen”.
- Re-fetch: curl GitHub HTML 200 (347,447 B) + raw README 200 (15,287 B). How read: curl raw HTML + raw README.
- Results line check: README verbatim: "**A Python coding benchmark that scores model–harness configurations, not models in isolation.**" / "It ships 95 tasks across 11 categories, each graded by an independent pytest grader" / "MiHaCoBench scores whatever produced the solutions — Claude Code, GitHub Copilot, OpenAI Codex, your own agent, or a human." No results/leaderboard file and no ≥2-configuration scored line in README (grep: no leaderboard/published rows).
- Verdict: **CONFIRMED (Tier E)** — benchmark tool/suite (95 tasks) with no published multi-harness results, as inventoried. Sells a contestant: no evidence.
- Confidence: high.

### R2-4. mrexodia/harness-benchmark (fishing game, blind rating) [Tier E]
- Inventory: https://github.com/mrexodia/harness-benchmark ; Tier E claim: pluggable harnesses (`./hc run --harness pi` example), 1 fishing-game task, blind human rating; “no scores seen”.
- Re-fetch: curl GitHub HTML 200 (271,401 B) + raw README 200 (13,167 B) + linked rating site https://mrexodia.github.io/harness-benchmark-site/ 200 (45,236 B; title “Blind Rating”). How read: curl raw HTML + raw README + JS site shell.
- Results line check: README verbatim: "The idea of comparing coding agents on a pixel-art fishing game comes from Otis' AI Lab, in [this video]" and "Blind rating, after all runs: … `python3 rating/report.py` # only works once both passes are locked". Rating site fetched is an interactive blinding page (“Blind Rating / Loading…”, clips + localStorage ratings) — no published ranked scores, no ≥2-harness results line. (Site presents runs for a visitor to rate; that is the study instrument, not results.)
- Verdict: **CONFIRMED (Tier E)** — harness/evaluator/rating tool with no published ≥2-agent results, as inventoried. Sells a contestant: no evidence. Note: linked site is a live rating instrument — if ratings are later exported/published this entry should be revisited.
- Confidence: medium-high (README fully read; site is script-rendered but its static shell contains no results table).

### R2-5. HarnessRank (harnessrank.net) [Tier E]
- Inventory: https://harnessrank.net ; Tier E claim: “No published full benchmark rows are available yet.” / “Data current as of — · terminal-bench-2.1 · — harnesses” (blank).
- Re-fetch: curl homepage 200 (9,871 B) + its data endpoint https://harnessrank.net/data/runs.js 200 (4,520 B). How read: curl raw HTML + JS data file (script-rendered board fallback per VERIFY rules).
- Results verbatim: homepage still prints "No published full benchmark rows are available yet." and "Data current as of — · terminal-bench-2.1 · — harnesses" — but runs.js now contains 4 scored rows, all gpt-5.5/medium on terminal-bench-2.1 (89 tasks): `"harness_name": "Pi" … "score_mean": "0.759551" … "rank": 1` (5 runs) / `"harness_name": "Oh My Pi" … "score_mean": "0.741573" … "rank": 2` (5 runs) / `"harness_name": "Opencode" … "score_mean": "0.726592" … "rank": 3` (3 runs) / `"harness_name": "Codex" … "score_mean": "0.711610" … "rank": 4` (3 runs).
- Verdict: **CORRECTED (Tier E → published board, stale homepage banner)** — old: no published rows. New: data/runs.js publishes a same-model (gpt-5.5, medium effort) Tier A board (Pi 0.7596 > Oh My Pi 0.7416 > Opencode 0.7266 > Codex 0.7116 on TB2.1 89 tasks); the HTML banner text is stale and contradicts its own data file. Cite runs.js numbers, not the banner. Sells a contestant: no evidence.
- Confidence: high.

### R2-6. OpenCastor Agent Harness Evaluator Leaderboard [Tier E]
- Inventory: https://github.com/craigm26/OpenCastor (+ https://craigm26.github.io/OpenCastor/ shell 1,189 B); Tier E/scope-unclear claim: robotics harness evaluator, shell only — “no per-config scores were readable”.
- Re-fetch: curl GitHub HTML 200 (439,209 B) + raw README 200 (20,106 B) + leaderboard shell 200 (1,189 B, unchanged) + JS bundle /OpenCastor/assets/index-CdWCm41n.js 200 (240,871 B). How read: curl raw HTML + JS bundle (script-rendered board).
- Results verbatim (bundle): tier entry "Pi5 + Hailo-8L" rank 1 `"id":"Fleet_Pi5_Berlin" … "model":"gemini-2.5-flash",score:.9241 … "harnessConfig":"lower_cost / thinking_budget=2048 / drift_detection=true"`; Server tier rank 1 `"id":"CloudFleet_NYC" … "model":"claude-sonnet-4-6",score:.9801`; preset scores `"lower_cost" … ohb1_score:.6541`, `"quality_first" … ohb1_score:.9801`. Bundle also self-labels: "Submitted via the OpenCastor demo leaderboard." / footer feedback title "[Demo Feedback]".
- Verdict: **CORRECTED (scope/provenance)** — old: shell only, nothing readable. New: the JS bundle hard-codes a full OHB-1 leaderboard (robotics tasks, harness *configurations* × hardware tiers × models, scores 0–1). However the page itself calls it a “demo leaderboard” and entries are seeded demo fleets (Fleet_Pi5_Berlin etc.), so these must NOT be counted as measured benchmark results. Tier E/scope-unclear (robotics, adjacent) stands — confirmed as a demo board with displayed scores, not as evidence of real runs. Sells a contestant: yes-adjacent (author's OpenCastor configs are the subjects; demo champions are presets).
- Confidence: medium (bundle read directly; demo-vs-real provenance rests on the page's own “demo” labelling).

### R2-7. Pasquale Minervini (neuralnoise.com) — [WIP] Benchmarking Local LLMs Against Coding Agent Harnesses [Tier E]
- Inventory: https://neuralnoise.com/2026/harness-bench-wip/ ; Tier E listing claim vs lane body (d4-community-b.md) which already records full results: 17 model-quants × 5 harnesses × 16 tasks = 1360 runs; harness marginals pi 123/160 76.9% / qwen 120/160 75.0% / claude 106/160 66.2% / opencode 102/160 63.8% / aider 100/160 62.5%.
- Re-fetch: curl 200 (62,408 B). How read: curl raw HTML.
- Results verbatim: "pairs local LLMs (served via llama.cpp's llama-server) with agent harnesses (Aider, Claude Code, OpenCode, Pi, Qwen CLI) on 16 software-engineering tasks" / "The single perfect cell on the matrix is Qwen3.6-27B (UD-Q4_K_XL) + pi – 16/16 at ~207 s/task." / marginals "pi 123/160 76.9% 163 s / qwen 120/160 75.0% 191 s / claude 106/160 66.2% 306 s / opencode 102/160 63.8% 271 s / aider 100/160 62.5% 384 s" — all match the lane body.
- Verdict: **CORRECTED (Tier E listing is wrong; entry is a published Tier A/B matrix)** — the inventory Tier E short-list placement contradicts its own lane body. Correct classification: Tier A cells (same model×harness matrix) with Tier B marginals; 16 tasks, 1360 runs claimed. Do not count as “tool with no published results.” Sells a contestant: no. (Name collision with unrelated Harness-Bench boards — key on neuralnoise.com URL + owner, as inventoried.)
- Confidence: high.

### R2-8. ribauderie/HarnessAnalysis [Tier E]
- Inventory: https://github.com/ribauderie/HarnessAnalysis ; Tier E claim: OpenCode only published (others “Planning”); run #4 2026-12-21; binary 259.053 MB, install 1.88 s.
- Re-fetch: curl GitHub HTML 200 (229,498 B) + raw README 200 (5,119 B) + raw OPENCODE.md 200 (17,107 B) + raw results/opencode/latest.json 200 (40,287 B). How read: curl raw HTML + raw files.
- Results verbatim: README table "| OpenCode | [OPENCODE.md](OPENCODE.md) | … | Active |" vs "| Claude Code | Planning | — | Planned |" (Codex/Cursor CLI/Aider/Gemini CLI likewise). OPENCODE.md: "**Status: PASS** (7/7 scenarios verified) · **OpenCode 2.6.6**" / "Run timestamp: `2026-12-21T11:51:22Z`" / "| Installer end-to-end | 1.98 s |" / "| Installed binary | 259.05 MB |" — single-harness overhead report (mock provider, “Model quality is out of scope”), no ≥2-harness results line.
- Verdict: **CONFIRMED (Tier E)** — mechanism is Tier D but only one harness published, so not a comparison yet, exactly as inventoried. Sells a contestant: no.
- Confidence: high.

### R2-9. thoughtlesslabs harness benchmark (Bluesky announcement) [Tier E]
- Inventory: (no URL) — Bluesky post at://did:plc:7ndjxn3wn2fx2cfyqqe7e4ge/app.bsky.feed.post/3msdqzgwloj2r (2026-08-05); claim: list only, no numbers.
- Re-fetch: curl https://public.api.bsky.app/xrpc/app.bsky.feed.getPostThread?uri=at://did:plc:…/3msdqzgwloj2r 200 (1,140 B JSON). How read: public Bluesky API (no login attempted).
- Results verbatim (full post text): "the thoughtlesslabs harness benchmark is now available:\n\n1. codex - fine\n2. opencode - fine\n3. claude code - fine\n4. cursor - fine\n5. t3 - fine" — author handle thoughtlesslabs.bsky.social, createdAt 2026-08-05T14:39:57.162Z. No linked results page in the post object; no models/tasks/scores.
- Verdict: **CONFIRMED (Tier E lead only)** — announcement exists verbatim as inventoried; there is no published measurement to verify. NOT A COMPARISON as published (qualitative “fine” list only). Sells a contestant: unclear/no evidence.
- Confidence: high (existence/text); low (any underlying benchmark — none shown).

### R2-10. IBM Research (Hugging Face blog) — CUGA vs Hermes vs Deep Agents [Adjacent/X]
- Inventory: https://huggingface.co/blog/ibm-research/cuga-harness ; X claim: Tier A by design but adjacent (AppWorld, not coding; setups not identical). Lane headline: CUGA 81.1 (73/90) / Hermes 46.7 (42/90) / Deep Agents 30.0 (27/90).
- Re-fetch: curl 200 (199,252 B). How read: curl raw HTML.
- Results verbatim: "Every harness used the same open-weight model, GLM-5.3-flash, on the same 90 tasks in 30 scenarios, with one attempt per task." / "CUGA 81.1 (73/90) 66.7 (20/30) Hermes 46.7 (42/90) 26.7 (8/30) Deep Agents 30.0 (27/90) 6.7 (2/30)" / caveat "The setups were not identical (see the setup table above)."
- Verdict: **CONFIRMED (adjacent)** — same-model 3-harness comparison confirmed verbatim; keep in Adjacent/X (AppWorld API tasks, not coding), do not count in coding Tier A. Tier A by design within its adjacent scope. Sells a contestant: yes (CUGA is IBM's harness; IBM authors the post — caveat printed on page).
- Confidence: high.

### R2-11. Korean (Tistory) — calib “Codex vs Claude Code 완벽 비교 2025” [Adjacent/X]
- Inventory: https://calib.tistory.com/entry/… ; X claim: spec-table survey, no run; table “코드 자동완성 속도 < 100ms, 200-500ms … 자연어 이해 정확도 85%, 95% … 최대 토큰 처리량 4,096, 200,000+”.
- Re-fetch: curl 200 (84,695 B). How read: curl raw HTML.
- Results verbatim: title/date "Codex vs Claude Code 완벽 비교 2025: AI 코딩 도우미 선택 가이드 … 2025. 6. 15. 09:52" / table "비교 항목 OpenAI Codex Claude Code 우위 코드 자동완성 속도 < 100ms 200-500ms Codex ✅ 자연어 이해 정확도 85% 95% Claude ✅ 최대 토큰 처리량 4,096 200,000+ Claude ✅". No task run described (feature/spec survey + hypothetical ROI arithmetic).
- Verdict: **CONFIRMED (adjacent survey, NOT A COMPARISON by measurement)** — X placement and “no run” claim confirmed. Sells a contestant: no.
- Confidence: high.

### R2-12. Korean (Velog) — “코딩 에이전트 8가지(2026)” 8-agent survey [Adjacent/X]
- Inventory: https://velog.io/@pjy1147/… ; X claim: 8-agent feature/price survey, no run; cites SWE-bench Pro 69.2% / Terminal-Bench 2.1 83.4% second-hand.
- Re-fetch: curl 200 (79,612 B). How read: curl raw HTML.
- Results verbatim: "코딩 에이전트 8가지(2026) lull · 2026년 6월 22일" / roster "1. Claude Code (Anthropic) 2. OpenAI Codex (OpenAI) 3. Cursor (Anysphere) 4. Windsurf → Devin Desktop (Cognition AI) 5. GitHub Copilot (Microsoft/GitHub) 6. Aider (오픈소스) 7. Devin (Cognition AI) 8. Sweep (sweepai)" / "Claude Code를 시작으로 주요 코딩 에이전트를 직접 비교 정리한 글입니다. 가격 및 기능은 2026년 6월 기준입니다." / second-hand figures "SWE-bench Pro 69.2% (Opus 4.8 기준), Terminal-Bench 2.1 78.9%" (Claude Code) and "Terminal-Bench 2.1 1위 (83.4%)" (Codex). No own run.
- Verdict: **CONFIRMED (adjacent survey, NOT A COMPARISON by measurement)** — as inventoried. Sells a contestant: no.
- Confidence: high.

### R2-13. note (Japanese) — snow3labo Freehand summary [Adjacent/X]
- Inventory: https://note.com/cheeky_acacia728/n/n57ccad644dd0 ; X claim: explicit 3-part summary of known arXiv:2612.02442 — do not count; claims “全11設定で勝利。平均5.1ポイント上回った”, “約49%低い”, “17〜62%長く”.
- Re-fetch: curl 200 (214,269 B). How read: curl raw HTML.
- Results verbatim: "Claude Codeに「11戦全勝」した無料ツールFreehand（第1回）｜勝因は"引き算"だった snow3labo 2026年12月9日" / "各モデルの公式ハーネス（Codex、Claude Code、Gemini CLI）に全11設定で勝利。平均5.1ポイント上回った コスト：1タスクあたり平均で約49%低い 速度：条件をそろえた再実行では、他のハーネスはFreehandより17〜62%長くかかった" / caveat "これは著者ら自身による評価です。第三者による再現検証はこれからです。" Source line cites arXiv:2612.02442 / github.com/microsoft/FreeHand.
- Verdict: **CONFIRMED as DUPLICATE/copy of known Freehand paper (do not count)** — verdict token: CONFIRMED (known copy); in count terms treat as DUPLICATE OF arXiv:2612.02442 (round-1 community #42). No new run. Sells a contestant: no (summariser).
- Confidence: high.

### R2-14. Paper Trail (Balise Research) [Adjacent/X]
- Inventory: https://baliseresearch.com/paper-trail/ ; X claim: Tier B stacks, adjacent document tasks; fixed-model slice “Context layers · Claude Opus 5.5 fixed”, “Same model, same 150 tasks, 74.4-point spread”, top rows 96.7 / 93 / 77.3.
- Re-fetch: curl 200 (221,892 B). How read: curl raw HTML.
- Results verbatim: "Context layers · Claude Opus 5.5 fixed Score / 100 Vertesia context layer Vertesia agent 96.7 Vertesia context layer Mastra 93 Amazon S3 (raw files) Claude Code 77.3 … Same model, same 150 tasks, 74.4-point spread." / "9,832 real NASA docs (178,937 pages) 150 tasks (25 open · 125 held out) 45 configurations (12 labs · 10 backends) 3-model jury" / "Run by Eric Barroca, also CEO of Vertesia, a system on this leaderboard."
- Verdict: **CONFIRMED (adjacent)** — headline slice confirmed verbatim; keep in Adjacent/X (document Q&A/retrieval, not coding). Sells a contestant: yes (Vertesia — disclosed on page).
- Confidence: high.

### R2-15. Pawel Jozefiak (thoughts.jock.pl, Substack) [Adjacent/X]
- Inventory: https://thoughts.jock.pl/p/ai-coding-harness-agents-2026 ; X claim: documented capabilities + dated usage notes; “I have not run a new six-tool benchmark for this update.”; no numeric result.
- Re-fetch: curl 200 (234,370 B). How read: curl raw HTML.
- Results verbatim: "Claude Code vs Codex CLI vs Aider vs OpenCode vs Pi vs Cursor: Which AI Coding Harness Actually Works Without You? … Pawel Jozefiak Apr 15, 2026 … Updated 3 October 2026. This article started as my April notes on coding agents. … I have not run a new six-tool benchmark for this update." / "For the setup described in my original article, Claude Code was my choice for longer agent tasks." Page contains zero “%” figures (grep count 0).
- Verdict: **CONFIRMED (adjacent explainer, NOT A COMPARISON by measurement)** — negative result confirmed; do not count as a benchmark. Sells a contestant: no.
- Confidence: high.

### R2-16. Polish (POLPROG) — Claude Code vs Codex vs Gemini CLI survey + DeepSeek Harness analysis [Adjacent/X]
- Inventory: https://polprog.pl/en/learning/claude-code-vs-openai-codex-vs-gemini-cli (+ DSH piece …/deepseek-harness-vs-claude-code-codex-muse-code-2026); X claim: no own run; TB2.1 re-statement (83.8% / 83.1% / 78.9% …); DSH verdict “We found no public harness-identical benchmark”.
- Re-fetch: curl main article 200 (309,307 B) + curl DSH article 200 (323,054 B). How read: curl raw HTML (both).
- Results verbatim: main "Claude Code + Claude Fable 5, xhigh 83.8% / Codex + GPT-5.5, xhigh 83.1% / Claude Code + Claude Opus 4.8, high 78.9% / … Gemini CLI + Gemini 3 Pro / 3.1 Pro, high 65.8%" ; DSH piece "Is there a fair common benchmark of these harnesses? We found no public harness-identical benchmark".
- Verdict: **CONFIRMED (adjacent survey/copy, do not count as new run)** — both inventoried quotes confirmed verbatim on their respective primaries (note: the “no public harness-identical benchmark” line is on the DSH article, not the main comparison URL inventoried as primary — cite accordingly). Numbers trace to the known Terminal-Bench board. Sells a contestant: no.
- Confidence: high.

### R2-17. Qiita — SWE Atlas / Terminal-Bench evaluation-infrastructure explainer [Adjacent/X]
- Inventory: https://qiita.com/0h-n0/items/9e306e3b4fc659951b47 ; X claim: how-to explainer, no own run; “SWE Atlas 284タスク”; “SWE-bench Verifiedでは成功パッチの32.67%が解答漏洩に依存し”.
- Re-fetch: curl 200 (246,856 B). How read: curl raw HTML.
- Results verbatim: "Posted at 2026-08-04" (SWE Atlas・Terminal-Benchで構築するコーディングエージェント評価基盤) / "汚染耐性: ネットワーク隔離＋canary stringにより、SWE-benchで報告された32.67%の解答漏洩問題を構造的に回避" / "包括評価（SWE Atlas 284タスク）" / re-stated board "Codex CLI GPT-5.5 83.4% … Claude Code Opus 4.8 78.9% Gemini CLI Gemini 3.1 Pro 70.7%" (Terminal-Bench 2.1, July 2026). No original run claimed.
- Verdict: **CONFIRMED (adjacent explainer, NOT A COMPARISON by measurement)** — as inventoried; leaderboard rows are re-statements of known boards. Sells a contestant: no.
- Confidence: high.

## Leads found but could not open (exact errors, this round-2 run)
- cli-arena dev.to first attempt: curl HTTP 403, 0 bytes — succeeded on retry (HTTP 200, 82,557 B) plus DEV API JSON 200; not a blocker, recorded here because the 403 was observed.
- No other fetch failures in this slice: all 16 URL-bearing primaries returned HTTP 200 on the recorded fetch (GitHub HTML/README/raw files, dev.to, harnessrank.net + data/runs.js, OpenCastor shell + JS bundle, neuralnoise.com, Bluesky public API, huggingface.co, Tistory, Velog, note.com, baliseresearch.com, thoughts.jock.pl, polprog.pl ×2, qiita.com, mrexodia.github.io rating site). thoughtlesslabs has no http(s) URL by design (at:// URI only) — read via public Bluesky API, no login attempted.
- Script-rendered boards resolved via data endpoints (not left UNREADABLE): HarnessRank → /data/runs.js; OpenCastor → /assets/index-CdWCm41n.js; mrexodia rating site → static shell contains no scores (verdict rests on README + shell, confidence medium-high).

## Search queries / APIs used (so others do not repeat them)
- No search-engine queries run (verify = re-fetch primaries only; captures/ re-checked — INDEX.txt unchanged, no new captures; q29 touch noted per-entry).
- Bulk script: work/verify-community/fetch.py (targets parsed from inventory.md Tier E/Adjacent sections by lane rule; curl -sL, generic UA, 20s timeout, 1s pause; GitHub + raw README/HEAD files; outputs in work/verify-community/fetch_results.json + fetch.log).
- Follow-up endpoints (each fetched once): https://dev.to/api/articles/p12bbbb/why-most-ai-coding-cli-benchmarks-are-broken-and-how-i-built-cli-arena-to-fix-mine-2ld7 ; https://harnessrank.net/data/runs.js ; https://craigm26.github.io/OpenCastor/assets/index-CdWCm41n.js ; https://mrexodia.github.io/harness-benchmark-site/ ; https://public.api.bsky.app/xrpc/app.bsky.feed.getPostThread?uri=at://did:plc:7ndjxn3wn2fx2cfyqqe7e4ge/app.bsky.feed.post/3msdqzgwloj2r ; https://polprog.pl/en/learning/deepseek-harness-vs-claude-code-codex-muse-code-2026 ; raw.githubusercontent.com/Airine/coding-harness-benchmark/HEAD/web/benchmark-results.json ; raw.githubusercontent.com/ribauderie/HarnessAnalysis/HEAD/{README.md,OPENCODE.md,results/opencode/latest.json}.

## Counts (round 2, this file)
- Entries given a verdict in this round: 17 (Tier E = 9: R2-1…R2-9; Adjacent/X = 8: R2-10…R2-17).
  - CONFIRMED: 13 (R2-1, R2-3, R2-4, R2-8, R2-9 [Tier E confirmed; also NOT A COMPARISON as published], R2-10, R2-11, R2-12, R2-13 [CONFIRMED known-copy — see DUPLICATE note], R2-14, R2-15, R2-16, R2-17)
  - CORRECTED: 4 (R2-2 cli-arena Tier E→published micro-comparison; R2-5 HarnessRank Tier E→published board; R2-6 OpenCastor shell→demo board in bundle; R2-7 Pasquale Tier E listing→published matrix)
  - NOT A COMPARISON (standalone): 0 additional (R2-9, R2-11, R2-12, R2-15, R2-17 are CONFIRMED as Tier E/X negative records with “not a comparison by measurement” noted; R2-13 is a duplicate copy — see below)
  - UNREADABLE: 0
  - DUPLICATE: 0 as sole verdict token (R2-13 snow3labo note = DUPLICATE/copy of known arXiv:2612.02442 Freehand — do not count)
- Community slice across BOTH rounds: 160 (round 1, verify-community.md) + 17 (round 2, this file) = 177 entries with verdicts. Round-1 tally: CONFIRMED 133 / CORRECTED 16 / UNREADABLE 11. Combined tally: CONFIRMED 146 / CORRECTED 20 / UNREADABLE 11.
- Entries in the community slice still without a verdict: NONE by the lane rule (d4-community*.md / d5-social*.md / d6-nonenglish*.md / d8-github.md): all Tier A/B/C/D/F ### entries (160) + all Tier E (9) + all Adjacent/X (8) community-lane entries now have a verdict. Out-of-slice remainder for other lanes: Tier E/X entries whose lanes are only d1/d2/d3/d7 (boards/papers/vendors/dimensions) — not this slice; plus the 14 known-only items with no lane body (VERIFY PRIORITY 3, inventory end-list) which have no community lane file and are therefore not community-slice entries.
- Status: FINAL for round 2.
