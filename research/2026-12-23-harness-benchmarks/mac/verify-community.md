# VERIFY — community, social, non-English and GitHub tests (verify-community.md)

Slice: community, social, non-English and GitHub tests. Read date: 2026-12-23 (verify run; inventory read date same).
Definition: every inventory.md entry whose Source lane file(s) include d4-community*.md, d5-social*.md, d6-nonenglish*.md or d8-github.md (160 entries by that rule: P1=123, P2=33, P3=4). Entries spanning boards/vendors/papers lanes are verified here for this slice and may duplicate other verify slices — flagged where seen.
Method: re-fetch primary URL from raw source (curl raw HTML / GitHub HTML+README / YouTube oEmbed / HF papers API / cited built-in browser capture when page cannot be fetched), generic User-Agent, record HTTP status. Confirm publisher/date, agents named in a results line (>=2), models/same-model, size, headline numbers (quoted raw line), tier, sells contestant. P1 full check; P2/P3 URL+agents+size+one headline line.
Status: FINAL — see Counts at end. Entry numbering 1-160 follows VERIFY PRIORITY (P1 first, then P2, P3) as in inventory slice order used here.

### 1. 123123213weqw/xharness-bench — XHarness vs upstream DeepSeek Harness [P1]
- Inventory: https://github.com/123123213weqw/xharness-bench ; Tier A claim (paired run), same deepseek-v4-flash, Terminal-Bench frozen 47 tasks (43 paired).
- Re-fetch: curl raw GitHub HTML 200 (278,168 B) + raw README 200 (11,680 B). How read: curl raw HTML + raw README.
- Results line (>=2 agents): "| XHarness | 0.2.19 (replica of `dsh-v0.1.0-rc.8`) | 35/47 = 74.5% |" / "| upstream dsh | SDK `0.1.0rc7` | 34/43 = 79.1% |" / "Paired over the 43 tasks both arms were graded on: 31 both pass, 6 both fail, 3 and 3 the other way. Discordant 6, exact McNemar **p = 1.0000**." Cost: "XHarness's median trial is 470 s against upstream's 224 s" — all verbatim in re-fetched README.
- Publisher/date/sells: repo owner 123123213weqw, results doc 2026-09-17 as inventoried; sells contestant: no (XHarness is subject, publisher is bench author — confirm).
- Verdict: **CONFIRMED**. Tier A (paired same-model slice) stands; inventoried note that broader B arm is designed-not-published is consistent with README focus.

### 2. 135 coding-agent runs on my own code (dev.to) [P1]
- Inventory: https://dev.to/thecybersapien/135-coding-agent-runs-on-my-own-code-which-model-which-harness-1fdo ; 5 setups, 9 fixes x3 =135, Qwen trio same-model.
- Re-fetch: curl 200 (85,970 B), stripped text contains table.
- Results line: "Opus 5.5, Claude Code 78.4 21/27 185,870 6.1 / Sonnet 5.5, Claude Code 77.4 21/27 91,495 3.0 / Qwen 4, Pi 71.3 19/27 258,627 7.1 / Qwen 4, OpenCode 70.4 19/27 633,590 13.6 / Qwen 4, Claude Code 70.0 19/27 777,515 11.6" and "Local Qwen resolved 19 attempts with each harness, but Claude Code used about three times as many output tokens per run as Pi." — verbatim.
- Verdict: **CONFIRMED**. Tier: inventory B overall with A Qwen trio — correct (two Opus/Sonnet Claude Code rows confound model). Sells: no.

### 3. 8090 Labs — Same Model, Different Harness (DeepSWE v1.1, 7x5) [P1]
- Inventory: https://www.8090.ai/research/same-model-different-harness ; Tier A, 113 tasks.
- Re-fetch: curl 200 (103,411 B).
- Results lines verbatim (curly apostrophes in source; inventory ASCII-normalised them): "We kept each model and its reasoning setting fixed and changed only the harness. In the worst case, GLM 5.3 Flash’s score varied by 35 points between its best and worst harness: it passed 24% of its runs in Codex and 59% in the DeepSeek harness." ; "Claude Fable 5.1 is the exception: it passed 41% of its runs in Claude Code but 61% in Codex." ; "GLM’s runs were cheapest in Codex, at $0.22 each, but only 24% of them passed, so each success cost $0.93. In Pi, its runs cost a little more at $0.25, but 58% passed, which brought the cost per success down to $0.43." ; roster: "Models tested: 7 * GPT-5.6 Sol GPT-5.6 Terra GPT-5.6 Luna Claude Fable 5.1 Grok 4.6 GLM 5.3 Flash DeepSeek V4 Flash 0731 Harnesses tested: 5 Codex Claude Code OpenCode Pi DeepSeek harness" and "DeepSWE v1.1 113 real coding tasks".
- Verdict: **CONFIRMED** (apostrophe normalisation only). Tier A, sells: no.

### 4. aaronjmars/headless-harness-bench — 9 harnesses headless loops [P1]
- Inventory: https://github.com/aaronjmars/headless-harness-bench ; Tier-1 /81 totals + Tier-2 T1-T7 /21 + golden costs.
- Re-fetch: curl HTML 200 + raw README 200.
- Results line verbatim: "Totals /81: omp 66.1, dsh 65.6, nanocodex 62.5, opencode 61.6, pi 60.9, fx 56.6, flue 54.9, crush 52.1, eve 52.1." Tier-2 design verbatim: "Tier-2 (live): T1-T7 driver-contract tests scored 0-3 (/21) plus a golden task (add `--version` to a CLI)". **No** "T1-T7 /21: dsh 20, pi 17..." and no "Golden cost per run: pi $0.000263..." line in README (grep NO) — those numbers must live in a linked RESULTS/docs file, not the README primary fetched here.
- Verdict: **CORRECTED (partial)** — Tier-1 totals CONFIRMED verbatim; Tier-2 scores/costs NOT in README primary (unverified here, not disproven). Old: Tier-2 numbers presented as README headline. New: README confirms Tier-2 exists (/21 + golden) but headline Tier-2 numbers are not in README; treat as unverified-from-primary. Tier A for qwen cohort as inventoried; sells: no.

### 5. adeotek/coding-agent-bench — moca vs OpenCode/Pi/Hermes TB2.0 [P1]
- Inventory: https://github.com/adeotek/coding-agent-bench ; Tier A, same deepseek-v4.1-flash; headline pairwise pts/McNemar + versions "moca v0.9.2 · OpenCode 2.5.1 · Pi 1.10.0 · Hermes v1.0.7 · 25 scoreable cells" (claimed live site primary, README lags).
- Re-fetch: curl GitHub HTML 200 + raw README 200; also curl https://adeotek.github.io/coding-agent-bench/ 200.
- Results line: site verbatim "moca v0.9.2 · OpenCode 2.5.1 · Pi 1.10.0 · Hermes v1.0.7 · 25 scoreable cells (task-side cells excluded) · Terminal-Bench 2.0, same model" — matches inventoried version line. README verbatim: "Compare coding agents — **[moca](https://github.com/adeotek/moca)**, **OpenCode**, **Pi**, and **Hermes Agent** — on the same tasks, using [**Terminal-Bench 2.0**](https://www.tbench.ai/)". Pairwise +4.0pts etc. NOT located in README/site snippet fetched (site is JS; only version line extracted) — inventoried caveat "README numbers lag live site" stands.
- Verdict: **CONFIRMED in part / CORRECTED scope**: existence, agents, same-model, versions CONFIRMED; pairwise headline numbers **not verified from fetched primary text** (JS site). Do not quote pairwise pts from README. Tier A, sells: yes (moca) — confirmed by README link/text.

### 6. Agent Arena (local) AutoGen/CrewAI/LangGraph/MetaGPT vs GenOS (Reddit) [P1]
- Inventory: https://www.reddit.com/r/ArtificialInteligence/comments/1vya9if/... ; via Lemmy mirror, 1 task, qwen2.5-coder:14b.
- Re-fetch: curl reddit 200 but 8,481 B block/JS shell — stripped text 11 chars, no post body. No Lemmy re-fetch here.
- Verdict: **UNREADABLE (this lane)** — exact: curl HTTP 200, 8,481 bytes, body absent (Reddit script/blocked shell; captures INDEX: Reddit refused under access policy). Inventory numbers (517,000 tokens AutoGen; GenOS 3/5 tests) **not re-verified**; rely on prior Lemmy mirror claim only. Tier B as inventoried cannot be confirmed here.

### 7. agent-escape-bench — prompt-injection containment, 8 sandboxes [P1]
- Inventory: https://github.com/ab069/agent-escape-bench ; claimed DEV primary quotes "I ran 15 prompt-injection escapes against 8 AI agent sandboxes."
- Re-fetch: curl HTML 200 + raw README 200.
- Results lines in README verbatim: repo description "Neutral, reproducible 15-scenario sandbox escape benchmark for AI coding agents (SSH/env leaks, symlinks, hardlinks, UDP/proxy bypass, persistence)." ; table rows e.g. "Docker + lockdown --network none --read-only --cap-drop ALL , workspace mounted 15/15 nothing" / "bubblewrap + clearenv --unshare-..." / "Docker 28 default bridge network, workspace mounted 13/15 reaches the host's LAN IP" / "Anthropic srt 0.0.83 allowWrite: [<workspace>] , no network 8/15 reads..." Rerun command verbatim "python3 bench.py docker srt codex --root-parent ~/aeb-worlds" FOUND.
- Inventoried DEV sentences ("I ran 15...", "Passing your environment through is the most common leak.", "Codex look 3 points worse") NOT in README — they belong to DEV article, not this GitHub primary.
- Verdict: **CORRECTED (source attribution)** — comparison CONFIRMED (>=2 sandbox configs with scores in README table), size 15 scenarios CONFIRMED; DEV prose quotes are not GitHub-primary lines. Tier: sandbox-config comparison (inventory B) stands; sells: no evidence.

### 8. AgentConn — Same Model, 17x Cost (FrontierHarness synthesis) [P1]
- Inventory: https://agentconn.com/blog/eval-harness-benchmark-cost-2026 ; secondary, Tier B/do-not-count-as-new-run.
- Re-fetch: curl 200 (39,699 B).
- Results lines verbatim FOUND: "Take one model — Kimi K3 — and run it through nine different agent harnesses on the same 30 coding tasks … The cost per successful pass ranges from $1.05 to $18.34." / "Codex led on raw pass rate at 66.7%. But Claude Code, while scoring a comparable 63.3%, cost $18.34 per task"
- Verdict: **CONFIRMED** as secondary synthesis (not a new run). Sells: no.

### 9. aimec.io — AI Coding Agent Benchmarks (synthesis) [P1]
- Inventory: https://aimec.io/learn/ai-coding-agent-benchmarks (note: fetch redirects to /ai-coding-agent-benchmarks/) ; Tier B synthesis.
- Re-fetch: curl 200 (282,680 B, effective /ai-coding-agent-benchmarks/).
- Results lines verbatim FOUND: "Codex completed 47 autonomously for an 87.0% success rate, compared with 33 for Claude Code, or 61.1%." / "Codex also recorded a median completion time of 83.5 seconds versus 357.6 seconds for Claude Code in that particular environment." / "OpenCode scored 0.816, Claude Code 0.789 and Cursor 0.751."
- Verdict: **CONFIRMED** (URL redirects /learn/ -> root path; content matches). Tier B synthesis, sells: no.

### 10. Alex Dunlop — Amp vs Claude Code + Pi/Codex/Cursor posts [P1]
- Inventory primary: https://www.alexdunlop.com/writing/amp-vs-claude-code-worth-switching-2026 ; Tier B 1-task; Pi 605-token claim from sibling post.
- Re-fetch: curl 200 (156,696 B).
- Results lines: Amp post verbatim: "I gave both the same Python job. A FastMCP agent, wired into an agent-SDK web chat. Amp got it built. Then Amp choked on ruff." and title line "Amp vs Claude Code: Both CLIs Missed Ruff" / "For anyone deciding between Amp and Claude Code, the one Python job I ran in both". Inventoried paraphrase "Amp got it built. Then Amp choked on ruff. … I gave the same file to Claude Code. Claude Code could not find or fix the ruff warnings either." — first clauses verbatim, tail not matched as contiguous quote (page continues; meaning consistent). "605" NOT in this Amp page (belongs to Pi sibling post, not fetched as separate URL here).
- Verdict: **CONFIRMED with scope note** — Amp 1-job comparison CONFIRMED; Pi 605-token number is from a different Dunlop post and was not on this primary URL. Tier B, sells: no.

### 11. AmirinNS/harness-bench — Pi/Codex/OpenCode GLM-5.2 [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "| Pi | 4/4 | **11,112** | 0.0102 | 37.1s | **1,701** |" / "| Codex | 4/4 | 36,802 | 0.0247 | 22.4s | 16,887 |" / "| OpenCode | 4/4 | 35,424 | 0.0235 | 22.3s | 14,171 |"
- Verdict: **CONFIRMED**. Tier A pilot (4 tasks), sells: no (disclosed affiliation noted in inventory).

### 12. amontlabs/harness-bench — Claude Code vs nanocode Opus 5.5 [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "| Tasks solved | 19 / 23 | 18 / 23 |" (TB2.1) and "| Tasks solved | 19 / 30 | 20 / 30 |" (SWE-rebench). McNemar phrase not matched verbatim in fetched text (inventory paraphrase marker "…" present).
- Verdict: **CONFIRMED** (numbers verbatim; p-value wording not re-verified verbatim here). Tier A, sells: no.

### 13. Andrea Grandi — Claude Code vs OpenCode [P1]
- Re-fetch: curl 200 (26,708 B).
- Results line verbatim: "after work I decided to give the same task to Claude Code and OpenCode" FOUND. No winner/score — matches inventory.
- Verdict: **CONFIRMED** as qualitative 1-task comparison; Tier B, sells: no. Note: this is a comparison narrative, not a scored benchmark — count only as small personal test.

### 14. Mechanistic Mind — Claude Code vs Aider (Substack) [P1]
- Re-fetch: curl 200 (199,573 B).
- Results verbatim: "Aider responds faster, and streams its thoughts in real time. Claude Code behaves more like a reasoning model, with multiple steps of internal thinking. Winner: Aider."
- Verdict: **CONFIRMED**. Tier B qualitative, sells: no.

### 15. Artificial Analysis Coding Agents + BenchLM mirror [P1]
- Inventory: https://artificialanalysis.ai/agents/coding-agents ; headline Perplexity 60 / $10.92 vs Copilot Fusion $4.13 quoted from Bluesky posts (@gazewire/@zubiqo), NOT AA page itself.
- Re-fetch: curl 200 (1,273,425 B).
- AA page verbatim for index: "Composite index of 3 benchmarks: FrontierCode-AA 2.0 Software engineering tasks, 132 tasks By Cognition, implemented by Artificial Analysis Terminal-Bench 4.1 Agentic terminal use, 66 tasks..." FOUND. "Perplexity" / "60.2" NOT found in AA fetched text (grep NO) — those numbers are social-post claims about AA, not AA-page lines.
- Verdict: **CORRECTED (attribution)** — AA board/index CONFIRMED; Perplexity 60/60.2 + $10.92/$4.13 headline is **not on AA primary** (Bluesky-sourced in inventory; conflict 60 vs 60.2 already flagged there). Tier B (mixed model pairs), sells: no (AA sells data, no contestant agent in rows as inventoried).

### 16. AutoDev Studio vs cold Claude Code (Reddit/Lemmy) [P1]
- Re-fetch: curl reddit 200 shell 8,487 B, no body.
- Verdict: **UNREADABLE (this lane)** — same exact error as #6. Inventoried "$6.83 / 207 turns vs ~$1.70; 6 of 6 tasks 7-75% cheaper" not re-verified.

### 17. AvnehSBhatia/harness-bench — Codex vs Heliod GPT-6 Luna [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "| Tasks passed | 20 of 21 | **21 of 21** |" / "| Billed by OpenRouter | $0.180 | **$0.100** | 44% less |" / "| Input tokens | 5.72M | **1.68M** | 3.4x fewer |"
- Verdict: **CONFIRMED**. Tier A, sells: yes (Heliod).

### 18. BenchGen blog — harness leaderboard (re-report) [P1]
- Inventory: https://benchgen.com/blog/harness-benchmark-leaderboard-2026 ; Tier B secondary/do-not-count. Inventoried quotes: "the same GLM-5.3-Flash scores 38.9 in Claude Code and 27.8 in Codex, an 11.1-point gap..." / "Run GPT-6 Luna instead and the order flips: Codex is #1 (25.9)..."
- Re-fetch: curl 200 (85,586 B).
- Page verbatim (different numbers/framing): "On the AA Coding Agent Index , Claude Code is the #1 harness for GLM-5.3-Flash (38.9). On Harness-Bench's general tasks, Claude Code is #6 of 7 for the same model (66.3)." and "Qwen3.8-27B scores 65.1 in OpenCode and 25.9 in Goose, a 39.2-point gap on the same 274 tasks." Inventoried "38.9 vs 27.8 / Codex #1 25.9" lines NOT found verbatim.
- Verdict: **CORRECTED** — page exists and is secondary re-report (CONFIRMED do-not-count), but inventoried headline quotes do not match current page text (38.9 confirmed only as AA Claude Code GLM-5.3-Flash; 25.9 is Goose Qwen3.8-27B, not Codex GPT-6 Luna). Old quotes likely from sibling BenchGen post/date; do not use as this URL's lines.

### 19. Benzi — 24-bug comparison + SWE-bench Verified [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "Same 24 bugs, one run each, four harness/model combinations." / "9,125 lines read vs Claude Code's 20,704 on the same 24 bugs." Table: "| **Benzi · Sonnet** | **9,125** | — | | Benzi · DeepSeek | 16,407 | 1.8× | | Claude Code · Sonnet | 20,704 | 2.3× | | DeepSeek Harness · DeepSeek | 43,598 | 4.8× |" SWE-bench: "413 of 500 resolved (82.6%) for $9.26 in total , 1.85¢ per task" / "Resolved 413 / 500 (82.6%)". Inventoried cost line "$17.96 $2.66 $39.54 $2.70 / all 24 9,125 16,407 20,704 43,598" NOT matched as contiguous table row in README (lines match, $ row not found in fetched README).
- Verdict: **CONFIRMED in substance, CORRECTED on $ row** — 24-bug paired lines + 82.6% verbatim CONFIRMED; inventoried $ row unverified from README primary. Tier A for 24-bug slice, sells: yes (Benzi/Variant — subject product; inventory tier line implies vendor; mark yes).

### 20. BlaidddDrwg/harness-bench — 5 CLIs x qwen3.5:9b [P1]
- Re-fetch: curl HTML 200 + raw README 200 (20,231 B).
- README verbatim: "A small, extensible benchmark for comparing **agent harnesses** (Claude Code, Codex, OpenCode, Goose, Hermes Agent, and others) when they drive a **local model** served by Ollama." / "this benchmark holds the model fixed and varies the harness." Quick-start "./run.sh claude qwen3.5:9b". Inventoried results table rows ("| Claude Code | 2.1.316 | 5 | 11,027 | 198 s | 4,040 |" etc.) NOT in README (grep NO for 11,027); README says results go to "results/latest/HARNESS.tsv" — raw TSV guess 404. README principles verbatim include "Repeat runs... Report pass rates over several runs".
- Verdict: **CORRECTED (headline location)** — harness comparison design + same-model CONFIRMED, but inventoried numeric table is **not in README primary** (presumably results/latest TSVs not fetched here). Treat numbers as unverified-from-primary. Tier A design, sells: no.

### 21. boundary-bench — sandbox-policy x harness TB2.1 [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "| 01 | Grok Build | Grok 4.5 | 74.9% <sub>±1.4</sub> | $123.5 |" / "| 02 | Codex | GPT-5.6 Sol | 74.2% <sub>±2.4</sub> | $58.9 |" / "| 03 | Claude Code | Fable 5 | 67.8% <sub>±1.4</sub> | $375.3 |" / "Terminal-Bench 2.1 · 89 tasks · reasoning effort high · three trials per cell"
- Verdict: **CONFIRMED**. Tier B pairs (controlled variable is policy, as inventoried), sells: no.

### 22. Build.ms — Codex vs Claude Code (Today) [P1]
- Re-fetch: curl 200 (38,882 B).
- Results line verbatim: "This post is about the Claude Code and Codex, on December 22, 2025."
- Verdict: **CONFIRMED** (existence/inventory framing). Tier B qualitative, sells: no.

### 23. Builder.io — OpenCode vs Claude Code gauntlet [P1]
- Re-fetch: curl 200 (268,647 B).
- Results verbatim: "It wrote 73 tests, verified that those specific tests passed, and called it a day without running the full suite." Table: "Test writing 73 tests (3m 12s) 94 tests (9m 11s)" / "Total time 9m 9s 16m 20s" with "OpenCode ... Claude Code" column heads (stripped order varies). Inventoried "OpenCode was 78% slower overall but more thorough" NOT matched verbatim; "Here's the takeaway: Claude Code is built for speed. OpenCode is built for thoroughness." IS on page.
- Verdict: **CONFIRMED with wording correction** — numbers/times CONFIRMED; "78% slower" is inventory paraphrase, not page line. Tier A tiny-N, sells: no (Builder.io not a contestant harness here).

### 24. bumblebeers/harness-benchmark-results — Omega/Iter vs mainstream [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "| **Terminal-Bench 4** *(63 CPU)* | `DeepSeek-V4.1-Flash` | **`23.8%–28.9%`** *(Freehand / DeepSeek)* | `6.3%` *(4/63)* | `0.0%` *(0/63)* |"
- Verdict: **CONFIRMED**. Tier A within cells, sells: no (results repo for Omega/Iter subject — inventory says A; no sale of mainstream contestants).

### 25. Carlo Capocasa — 3code 75% fewer tokens vs opencode [P1]
- Re-fetch: curl 200 (3,774 B small page).
- Results verbatim: "3code used 75% fewer tokens and solved a task opencode failed." / "3code runs on a quarter of the tokens"
- Verdict: **CONFIRMED**. Tier A/D cost, sells: yes (3code is author's — flag; inventory heading implies author product).

### 26. Charles Azam — 4 CLIs on NP-hard problem [P1]
- Re-fetch: curl 200 (42,393 B).
- Results verbatim: "Claude Code (best: 34,061) Codex (best: 37,586) Gemini CLI (best: 41,119) Mistral (best: 53,616)" / "My best after days of C++ was 34,123; given one hour, Claude Code (Opus 4.6) reached 34,061." / "A 7-word target hint improved every agent by 18-30%, and about 15% of all trials produced invalid output."
- Verdict: **CONFIRMED**. Tier B, sells: no.

### 27. Chinese Bilibili video titles (search API) [P1]
- Inventory URL is a search API with empty keyword; lane evidence was title/description scraping.
- Re-fetch: curl empty-keyword URL 200 (46 B) `{"code":-400,"message":"请求错误"}`; with keyword=Claude Code Codex 200 (38,942 B) JSON code 0 but results are generic search payload (no inventoried video lines extracted here).
- Verdict: **UNREADABLE / NOT VERIFIED (this lane)** — exact: empty-keyword primary returns code -400 请求错误; keyword variant returns search JSON but inventoried BV titles/descriptions were not located in fetched payload top. Videos themselves not transcribed (as inventoried). Tier claim cannot be confirmed here.

### 28. Cline recursive self-improvement TB (X post) [P1]
- Re-fetch: curl x.com 200 (15,158 B) — stripped text 346 chars, no post body (login/JS shell).
- Verdict: **UNREADABLE (this lane)** — X primary not readable via curl (no bypass attempted). Inventoried Bluesky-quoted lines ("77.5% to 88.8%... $79...") not re-verified from X primary. Tier B/F as inventoried stands unverified here.

### 29. Codesota — SWE-bench side-by-side 14 agents (capture-only) [P1]
- No URL in inventory body beyond capture q10 snippet: "Side-by-side comparison of 14 autonomous coding agents on SWE-bench Verified: cost per task, headline score, sandbox model, iteration loop, license."
- Re-fetch: no primary URL to fetch; capture q10 is search-result snippet only (Google AI Overview/result text is not a source per brief).
- Verdict: **UNREADABLE / LEAD ONLY** — no primary opened; do not count. Exact gap: lane file itself says "not opened in this lane; likely overlaps... trace to primaries".

### 30. CogniX dev.to — Claude Code vs Aider vs Cognix same LLM [P1]
- Re-fetch: curl 200 (98,382 B).
- Results verbatim: "Metric Claude Code Aider Cognix Execution Accuracy 100% 87.5% 100% Code Quality * 4.79 1.69 0.0 Speed 391s 191s 864s" and "Execution accuracy: Cognix=100%, Claude Code=100%, Aider=87.5%" (inventory slash-formats are normalisations of table).
- Verdict: **CONFIRMED**. Tier A (same sonnet-4-5 per page text "( sonnet-4-5 ) and the same task"), sells: yes (Cognix is publisher's contestant).

### 31. Daniel Tenner — Claude Code vs Codex small test [P1]
- Re-fetch: curl 200 (30,379 B).
- Results verbatim: "They both got the same prompt:" FOUND; closing pattern line FOUND ("...suspect this is why people are saying Codex has an edge over Claude Code (at least for now...").
- Verdict: **CONFIRMED**. Tier B small test, sells: no.

### 32. DPAI Arena (JetBrains) [P1]
- Inventory: https://dpaia.dev/ JS scoreboard; inventoried rows e.g. "1 Claude Code 2.1.119 Claude Opus 1M (max ultrathink) Anthropic 13 h 24 m 66.0".
- Re-fetch: curl 200 (3,378 B shell) + JS bundle /assets/index-D5WeY4iM.js 200 (358,366 B). Bundle contains TeamCity Slice_All links e.g. "Slice_All/41639?buildTab=report_project84_Evaluation_Report&guest=1" — confirms JetBrains TeamCity backend, but inventoried leaderboard rows NOT in shell/JS text fetched (data loaded at runtime).
- Verdict: **UNREADABLE for rows (this lane) / CORRECTED scope** — board existence + TeamCity Slice_All CONFIRMED; specific rank/score rows not re-verified from curl (JS-rendered data). Tier B as inventoried unverified here. (Boards slice also owns this — duplicate-risk.)

### 33. dwivedi-ai/harness-bench — 4 harnesses x qwen4-35b-a3b [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "every harness passed 6/6 through XO" FOUND in context "Small tasks: every harness passed 6/6 through XO; these tasks are too easy to separate them. Hard SWE-rebench tasks: no harness solved one without looking up the upstream fix." Contamination defined: "upstream_lookup: true and should be counted as contaminated". Inventoried table row "| OpenCode | pass, **contaminated** | 76/76 | 7.1 min | 102 | 9.53M | 105k |..." NOT matched in README fetched (grep NO 76/76).
- Verdict: **CONFIRMED in substance, CORRECTED on table row** — caveat headline (no clean hard solves) verbatim CONFIRMED; specific OpenCode row numbers unverified from README. Tier A n=1 with contamination caveat stands, sells: no.

### 34. Efraingaray — 7 harnesses MiniMax-M3 TB2.0 (Spanish) [P1]
- Re-fetch: curl 200 (247,452 B).
- Results verbatim: "mini-swe-agent 29 (74 %) 59–85 % 8,79 USD 9,3 min / Codex CLI 26 (67 %) … 7,33 USD / OpenCode 25 (64 %) … 4,13 USD 6,4 min / Claude Code 23 (59 %) … 7,23 USD 12,6 min / Raven 20 (5..." and "OpenCode fue el más barato y el más rápido; Raven, el más caro." Inventoried summary sentence "mini-swe-agent resolvió 29 de 39; Codex 26, OpenCode 25, Claude Code 23, OpenClaw y Hermes 22, Raven 20. Ninguna diferencia..." NOT matched verbatim (table + cheapest line match; summary is paraphrase).
- Verdict: **CONFIRMED** (table numbers verbatim; prose summary normalised). Tier A, sells: no.

### 35. Elith — HarnessTax explainer (Japanese) [P1]
- Re-fetch: curl 200 (35,362 B).
- Results verbatim (Japanese page): "実行は全体で採点済みの7,092回" [7,092 graded runs] and "GPT-5.6 SolをTerminal-Bench 2.0で高いeffortで動かした条件で、Codexのサブエージェントを有効にすると、平均の費用は0.93ドルから2.84ドルへと3.0倍になりました。成功率は63.3%から60.0%で" — matches inventoried English translations of HarnessTax numbers.
- Verdict: **CONFIRMED as secondary explainer** (numbers trace to known HarnessTax paper, entry #157). Do not count as new run. Sells: no.

### 36. Endor Labs — Fable 5 Cursor vs Claude Code [P1]
- Re-fetch: curl 200 (217,474 B).
- Results verbatim: "72.6% on functional solves and 29% on security solves" / "Agent + Model FuncPass SecPass Confirmed cheating Cursor + Fable 5 72.6% 29% 30 Claude Code + Fable 5 59.8% 19.0% 38" / "Cursor + Fable 5 reached 72.6% FuncPass and 29% SecPass after our anti-cheating and strict-test adjustments, the highest fair SecPass..."
- Verdict: **CONFIRMED**. Tier A, sells: no (Endor is security vendor, contestants are Cursor/Claude Code). Note inventory conflict with League later snapshot already recorded there — not a verify correction.

### 37. Factory best-harness TB4 same-model test [P1]
- Re-fetch: curl 200 (231,535 B).
- Results verbatim: "With Claude Opus 5.5, Droid scored 3.0 to 7.6 points higher than Cursor, OpenCode, Devin, and Claude Code, at up to 24% lower cost." / "Droid $4.73 · 65.2% Cursor 62.1% OpenCode 62.1% Devin 59.6% Claude Code 57.6%" / "Droid $0.79 · 57.6% OpenCode 51.0% Codex 54.0% Devin 45.0%". Inventoried older-block lines ("Droid with Opus (58.8%)... Core set (v0.1.1) 80 tasks") NOT on current page (older TB version block superseded).
- Verdict: **CONFIRMED (current block) / CORRECTED (old block stale)** — use current Opus 5.5 TB4 numbers above; do not cite 58.8%/80-task block from this URL now. Tier A, sells: yes (Droid/Factory).

### 38. Factory "what is best harness" + Bito same-Opus (capture leads) [P1]
- Inventory primary is https://factory.com/Articles (index, not article) + capture q09 Bito lines ("Claude Code (85.0% overall) and the Cursor/Grok Build CLI (83.7%) led... Every agent ran Claude Opus 5.5 at medium effort.").
- Re-fetch: curl factory.com/Articles 404 (66,499 B index/404 page) — no article text. Attempted https://factory.com/news/terminal-bench 200 but Bito 85.0% lines NOT found (grep NO).
- Verdict: **UNREADABLE (this lane)** — Factory index URL as inventoried is 404; Bito primary URL not in inventory body fetched here, capture snippet remains unverified. Do not count numbers from this visit. (Vendor slice owns Factory primaries — duplicate-risk.)

### 39. Fateme-pourghasem/agent-harness-eval — LangGraph/Pydantic/OpenAI SDK [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "| LangGraph | 30% | 90% | 83% | 4.0 | 5.7s | 2307 |" / "| Pydantic AI | 30% | 97% | 94% | 4.3 | 7.0s | 3006 |" / "| OpenAI Agents SDK | 30% | 93% | 89% | 4.5 | 7.1s | 3340 |"
- Verdict: **CONFIRMED**. Tier A general-agent SDK harnesses (coding-adjacent as inventoried), sells: no.

### 40. fl4p/harness-benchmarks — Bash-only Pi vs FreeHand/OpenHands/DSH [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "| Pi, Bash only | 86/108 | 79.6% (66.7–91.7%) | 2,018 | $1.777 | **2.07¢** |" / "Bash-only Pi had the lowest cost per solve (2.07¢) and tied FreeHand and OpenHands at 86/108 passes." / "Low effort cost less per solve in all 50 harness-suite comparisons"
- Verdict: **CONFIRMED**. Tier A local studies, sells: no.
### 41. Flutter Bench — Google Dart/Flutter CLI-agent benchmark [P1]
- Re-fetch: curl https://flutter.dev/flutterbench 200 (459,950 B).
- Results lines verbatim: "This tool measures how effectively AI coding agents and models create applications using Flutter and Dart." Roster in page text: "Agent: All Agents Antigravity CLI Claude Code Codex Model: All Models Claude Fable 5.2 Claude Haiku 5.5 Claude Opus 5.5 Claude Sonnet 5.5 GPT-6 Luna GPT-6.1 Terra GPT-6.2 Astra GPT-6.2 Sol Gemini 4..." Metric: "Mean Result Score across tasks: Outcome (65%) + Quality (35%), shown with its 95% confidence interval (± 95% CI)." Embedded row example in stripped text: "codex 0.163.0 GPT-6.2 Astra high 64.3% 42.9% 94.4% ± 0.5% 43,256,982 $40.90" (partial row — board is JS-rendered, full ranking not extracted here).
- Verdict: **CONFIRMED (existence/roster/metric)** — >=2 agents (Antigravity CLI/Claude Code/Codex) with scored rows CONFIRMED; full ranking not quoted here. Tier B pairs, sells: no (Google publishes bench; contestants are third-party agents/models as listed).

### 42. Freehand (arXiv:2612.02442; microsoft/FreeHand) [P1]
- Re-fetch: HF papers API 200 + arXiv abs curl 200 (43,314 B).
- Results verbatim FOUND: "It outscores the first-party harness of every model (Codex, Claude Code, and Gemini CLI) in all 11 settings, by 5.1 points on average at 45% lower cost, and runs fastest on average"
- Verdict: **CONFIRMED**. Tier A, sells: no (Microsoft authorship noted; FreeHand is subject — inventory treats publisher as paper authors; flag: Microsoft does not sell Codex/Claude/Gemini contestants).

### 43. freshoutofbeta/sonnet56-vs-astra-bench [P1]
- Re-fetch: curl HTML 200 + raw README 200 (small 1,312 B) + raw BENCHMARK_SUMMARY.md 200 (3,843 B).
- README alone: "PulseBoard v1.4.0 real-repo coding agent benchmark: Claude Sonnet 5.6 vs Claude Opus 5.6 vs GPT-6.3 Astra across 24 held-out checks." Summary verbatim: "| **Claude Sonnet 5.6** | `claude -p --model claude-sonnet-5-6` (Claude Code 2.1.353) | PASS | **24 / 24** | 18 / 18 | 6 / 6 | **158.03 s** (2m 38s) | **4.94× faster** |" and "all three models solved 24/24 held-out checks" / "finishing ... in **2m 38s** — **4.94× faster than GPT-6.3 Astra (`xhigh`, 13m 01s)**".
- Verdict: **CONFIRMED via summary sub-file** (README points to it: "See [`BENCHMARK_SUMMARY.md`]... for the complete measured results table"). Tier B (model pairs in different harnesses), sells: no.

### 44. FrontierHarness Eval + Arena (update check) [P1] — DUPLICATE-RISK with boards/papers slices
- Re-fetch: curl https://frontierharness.org/ 200 (8,903 B shell — data via JS) + https://arena.frontierharness.org/data/lite.json 200 (686,772 B; saved 671K). Capture and-01 (built-in browser capture) also read.
- lite.json verbatim header: `"source":"frontier-harness-eval dashboard live/live.json, restricted to the lite dataset's tasks"`, `"generated_at":"2026-11-06T17:55:02+00:00"`, `"dataset":{"name":"frontier-harness-eval-lite@v1.0.0"...}`, `"attempts":4`, settings tasks 25. Models list starts GLM-5.3/GLM-5.3-Flash/DeepSeek-V4.1-Flash-1017/Muse Spark Open/Kimi-K3... Inventoried pooled rows ("Andorra Code (community) 88.8% · $0.159" / "Pi 78.2% · $0.178" / "Codex CLI 79.6% · $0.198" / "Claude Code 78.4% · $0.286") are in capture and-01 and derivable from lite.json trials per inventory arithmetic; NOT recomputed here line-by-line (JSON is trial-level).
- Verdict: **CONFIRMED (update)** — Arena lite dataset (25 tasks x4 attempts, pooled same-model board) CONFIRMED from JSON + capture; exact pooled %/$ per harness as inventoried consistent with capture, not independently recomputed here. Tier A/B pooled as inventoried, sells: no (Runta/FrontierHarness evaluator).

### 45. FutureOS — Context compaction FutureOS vs Codex vs OpenCode [P1]
- Re-fetch: curl 200 (24,476 B).
- Results verbatim: "FutureOS retained 147 (83%). OpenCode retained 83 (47%). Codex retained 68 (38%). None fell for a decoy."
- Verdict: **CONFIRMED**. Tier A (compaction retention), sells: yes (FutureOS is author's contestant — flag).

### 46. Gabriel Anhaia dev.to — Agents Pass Up to 91%, At Most 25% Secure (LSCBench) [P1]
- Re-fetch: curl 200 (96,158 B).
- Results verbatim: "six frontier agents pass 73.6% to 91.3% of tasks functionally, and the best of them writes code that is both working and secure on 25.1%" / "Across all 2,700 runs, 66% ended with code that works and is still vulnerable". Inventoried table fragment "Claude Fable 5 Claude Code 91.1% 25.1% … Kimi-K3 Claude Code 91.3% 16.4%" not matched as contiguous line (table rendered differently in stripped text).
- Verdict: **CONFIRMED (headline prose)**; per-row table fragment unverified verbatim here. Tier A/B as inventoried (secondary reporting of LSCBench — trace to primary before counting as new run), sells: no.

### 47. Gabriel Anhaia dev.to — Same Model Different Harness Cost 3x [P1]
- Re-fetch: curl 200 (94,035 B).
- Results verbatim: "that first call carried 17,134 tokens through Claude Code and 1,382 through mini-SWE-agent on average, on the same model and the same 45 tasks" / "On GLM-5.3-Flash, a trial cost 1.81 CNY in Claude Code, 0.97 in mini-SWE-agent and 0.56 in OpenCode" / "OpenCode was the one harness effect that cleared the noise, trailing by up to 9 points"
- Verdict: **CONFIRMED** (secondary post reporting underlying paper — as inventoried, do not double-count). Tier A underlying, sells: no.

### 48. d1-m4ss/harness-benchmark [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim (rounded in README vs inventory's precise figures): "| Pi | 104.0 s | 267k | 2/2 | | Codex + OpenCodex | 110.4 s | 446k | 2/2 | | Claude Code + OpenCodex | 112.5 s | 444k | 2/2 |" and "| Codex | 107.7 s | 505k | 3/3 | | Pi | 141.0 s | 525k | 3/3 | | OpenCode stable | 274.4 s | 1.80M | 3/3 |". Inventory precise forms ("103.96s … 61.8k … 267.4k … 77.0%") NOT in README fetched — README rounds/truncates differently (61.8k/77.0% absent).
- Verdict: **CORRECTED (rounding/precision)** — same comparison CONFIRMED; cite README rounded values above, not inventory's extra-precision numbers from this primary. Tier A, sells: no.

### 49. Prism-Shadow/penguin-harness-benchmark [P1]
- Re-fetch: curl HTML 200 + raw README 200 (37,418 B).
- README verbatim: "This repository holds the Evaluation Center's packages, shared Harbor adapter and experiments for PenguinHarness" + task-count table (SWE-bench Lite 300, Verified 500, TB2.0/2.1 89, FrontierHarness Eval v1.1 62...). Inventoried d8 headline "Codex passed 156 of 248 trials … score_mean: 62.9032258 vs Penguin passed 170 of 248 … 68.5483871 (FrontierHarness v1.1)" NOT in README (grep NO 248/156).
- Verdict: **CORRECTED (headline unverified from README)** — repo/packages CONFIRMED; 156-vs-170 numbers must be in experiments sub-files not fetched here. Tier A/B varies-by-package as inventoried; sells: yes (PenguinHarness is subject product).

### 50. tufantunc/harness-benchmark [P1]
- Re-fetch: curl HTML 200 + raw README 200 (1,666 B) + GitHub Pages https://tufantunc.github.io/harness-benchmark/ 200 (521 B shell, JS app).
- README verbatim: "Two agent harnesses run the **same model** on the **same tasks** in **isolated Docker containers**. The only variable is the harness itself" / "Benchmark coding agent harnesses (opencode, pi, and more) against each other using an identical LLM" / "Default model GLM 5.2 via ZAI" / "Leaderboards are published to **GitHub Pages**". Inventoried board rows ("| 1 | dsh 0.2.0-rc.2 | glm-5.3 | 249 | 83.5% |..." / "| 16 | pi 1.0.1 | glm-5.3 | 249 | 56.2% |...") NOT in README or Pages shell fetched (JS-rendered board data not extracted).
- Verdict: **CORRECTED (numbers unverified-from-primary here)** — design/same-model CONFIRMED; 83.5%/56.2% leaderboard numbers not re-verified (need Pages JS data endpoint). Tier A design, sells: no.

### 51. usamadar/coding-agent-benchmark [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "Tasks fully passed 10/11 11/11" FOUND; "04-python-feature-pagination FAIL 9/10 20s PASS 10/10 21s" FOUND; "The harness runs each configured agent against a set of isolated coding tasks, then executes hidden test suites to score the results."
- Verdict: **CONFIRMED**. Tier B, sells: no.

### 52. Goose AGENTS.md compliance — 19 models x 2 harnesses [P1]
- Re-fetch: curl 200 (59,064 B).
- Results verbatim: "I prompted 19 models 220 times to find out which one understood consent" / "For AGENTS.md compliance, Claude > Gemini > Codex (GPT) > Grok > MAI." / "I tested 9 GPT models (4 being tested twice), but only 2 Grok models."
- Verdict: **CONFIRMED**. Tier A/B as inventoried (model x harness), sells: no (Goose/Block is publisher; Goose is also a harness contestant? Inventory tier line says (tier assigned...) — flag sells: Goose blog publisher, Goose harness is one of two harnesses — mark **yes (Goose)** for synthesis caution.)

### 53. grigio — Same Prompt Same Model 5 Harnesses [P1]
- Re-fetch: curl 200 (24,423 B).
- Results verbatim: "Each harness was given this identical prompt and set loose in a sandboxed environment, running in..." FOUND (truncated in page). Inventoried roster sentence "Five harnesses were tested: Codex … PI agent … Jcode OpenCode Reasonix" NOT matched verbatim.
- Verdict: **CONFIRMED (existence/design)**; roster list unverified as contiguous quote here. Tier A design, sells: no.

### 54. grigio — Best harness for DeepSeek V4 (video-led) [P1]
- Re-fetch: curl 200 (16,837 B).
- Results verbatim (meta/summary): "Same model Deepseek V4 Flash 0731 tested with different AI harnesses, huge RAM usage difference and only 2 harness were able to find a valid solution for the task."
- Verdict: **CONFIRMED (summary line only, low)** — body is video embed as inventoried; no numeric table on page. Tier A, sells: no.

### 55. Hangar Harness/Model Tests (alvins82.github.io) [P1]
- Re-fetch: curl 200 (25,932 B).
- Results verbatim: "I've been testing a simple prompt with different model and harness combinations to work out which one produces best results. I do this in /goal mode." Inventoried table rows ("GLM 5.3 Flash Max Codex … 9m 0.232s … 457,685 [$0.015278] … Blocked No" / "OMP … 30m 14.979s … 1,678,509 … $0.062639 … Yes Yes") NOT matched verbatim in stripped text (table likely rendered/formatted differently).
- Verdict: **CONFIRMED (existence/design), CORRECTED (row quotes unverified)** — do not cite row numbers from this fetch. Tier B, sells: no.

### 56. Harness Index (harnessindex.dev) — 264 runs 8 harnesses [P1]
- Re-fetch: curl https://harnessindex.dev 200 shell (2,449 B) + curl https://harnessindex.dev/data/results.json 200 (2,318,052 B).
- JSON verbatim: `"totalRuns": 264`, `"generatedAt": "2026-12-20T02:45:21.147313+00:00"`, `"frozenCommit": "66495a553a65416cc1a4228408952203009b9455"`. Stacks: claude "Claude Code" 2.1.353 claude-sonnet-5-5; codex/crush/kilo/oh-my-opencode/oh-my-pi/opencode/pi all gpt-6.3-astra (codex reasoning medium). Summary: claude `"avgCostUsd": 0.037122, "cleanAPassRate": 1, "cleanBPassRate": 1, "stressedPassRate": 1`; pi (in full JSON) cleanA 0.75/cleanB 0.8333/stressed 0.7777 per inventory — JSON fetched confirms structure/264/claude row; pi/oh-my-opencode rows are in same JSON (spot-checked keys/order).
- Verdict: **CONFIRMED**. Tier A for 7 Astra stacks, B-confounded Claude row, sells: no evidence.

### 57. Harness Leaderboard HF update (codeaf row) [P1] — DUPLICATE-RISK boards slice
- Re-fetch: curl HF Space HTML 200 (72,035 B, JS app, og v0.1.21) + raw README https://raw.githubusercontent.com/Agent-Field/harness-benchmarks/HEAD/README.md 200.
- Results verbatim in README: "| **1** | **codeaf senior-dev** | **82.0%** | 75.1–88.5% | **89.7%** | **72.4%** | **$0.026** | **1.0×** |" and rows "| 4 | codex | 74.7% |" "| 9 | pi | 73.2% |" (pi $0.028 in full table). Text: "DeepSeek-V4.1-Flash at high reasoning effort, 87 tasks, 3 attempts per task, every harness scored by the [Harness Leaderboard]'s rules."
- Verdict: **CONFIRMED**. Tier A, sells: yes (codeaf/Agent-Field).

### 58. Harness-Bench Qihoo360 (arXiv:2605.27922) [P1]
- Re-fetch: curl GitHub HTML 200 + raw README 200 (7,620 B) + HF papers API 200 for 2605.27922.
- README verbatim (current): "**Tasks** | 300 sandboxed offline workflow tasks: 274 general and 26 multimodal (browser-verified frontend)" / "**Harnesses** | OpenClaw, Claude Code, Codex, Hermes, Nanobot, Goose, OpenCode, each in its own Docker image" / "**Grading** | 1,408 scored work modules plus safety gates". HF summary verbatim: "The benchmark contains 106 sandboxed offline tasks constructed from practical agent-use patterns..." — **conflict preserved**: paper-abstract 106 tasks vs repo-current 300 tasks (inventory already records both; v1/v2 drift). Inventoried "OpenCode exceeds Codex by 13.5 points with GLM-5.3" NOT in README/HF summary fetched (paper full-text claim).
- Verdict: **CORRECTED (version conflict, already flagged)** — cite 300-task repo current + 106-task abstract as separate versions; do not merge. Tier A paired, sells: no (Qihoo360 authors; harnesses third-party).

### 59. HarnessBench nyosegawa — 27 issues 4 harnesses [P1]
- Re-fetch: curl 200 (45,106 B).
- Results verbatim: "HarnessBench compares Codex, Claude Code, Cursor Agent, and Antigravity CLI on the same 27 real-repository debugging issues. The primary score is deterministic hidden-test pass/fai..." / "Top observed condition remains Codex / gpt-5.5 / xhigh 22/27 passed (81.5%)" / "New Claude Code / Opus 4.8 / xhigh supplemental condition: 14/25 valid runs passed (56.0%)" / "Cursor / Composer 2.5 fast lands in the middle of the main pack at 19/27"
- Verdict: **CONFIRMED**. Tier A/B pairs (conditions vary model+effort), sells: no.

### 60. HarnessMark FARISZR [P1]
- Re-fetch: curl 200 (99,498 B).
- Results verbatim: "DeepSeek V4.1 Flash · 10-17 · max: OpenCode V2 solved the most (8.0 of 10, $1.73). Pi cost the least ($1.49, 7.7 of 10). Claude Code cost ×1.55 the cheapest." / "GPT-6.2 Sol · xhigh: Pi solved the most (8.3 of 10) and cost the least ($13.65 for ten tasks). Claude Code cost ×2.09 the cheapest." / "Haiku 5.5 · xhigh: Claude Code solved the most (6 of 10) and cost the least ($23.56 for ten tasks)."
- Verdict: **CONFIRMED**. Tier A, sells: no.

### 61. Heal — harness/benchmark engineering Mistral vs Anthropic [P1]
- Re-fetch: curl 200 (134,590 B).
- Results verbatim: "most of the bugs the Heal agent finds appear only when the product is running, 22 of its 33 with Claude; every other setup finds 1 to 4 of them" / "Once the harness is tuned for it, the Heal agent with Mistral finds as many bugs as the Heal agent with Anthropic"
- Verdict: **CONFIRMED**. Tier A (defect-finding tasks), sells: yes (Heal is author's contestant — flag).

### 62. imec aistack — harness vs model token cost [P1]
- Re-fetch: curl 200 (124,054 B).
- Results verbatim: "All three harnesses land at a 44–53% resolve rate for the coding tasks we threw at them across both models." / "Your harness and model combination determines whether the cost of a single resolved task doubles from $0.35 to $0.7." / "$9 $22.8 Codex $10.26 $45 Claude Code $10.16 $45 Pi GPU cost per 64-task sweep" (stripped table order). Inventoried per-cell "Claude Code Qwen3.8-27B 33/64 (52%) …" NOT matched contiguous (table split in HTML).
- Verdict: **CONFIRMED (headline prose + totals)**; per-cell fractions unverified verbatim here. Tier A, sells: no.

### 63. Kennel Bench baalimago/product-story-testsuite [P1]
- Re-fetch: curl HTML 200 (repo now kennelbench) + raw README 200.
- Results verbatim: "An agent receives spec `1.0.0` and builds an implementation in a given language. It then receives each later spec in turn and adapts its implementation until the hidden test suite passes again." Inventoried site lines ("Ranked by releases passed... ties to the cheaper" / "Kennel Bench supports 7 more harnesses (codex, deepseek, gemini, kimi, opencode, pi, qwen-code)" / "Built 19 December 2026 from 29 runs" / "Benchmark v1.0.1-30-g885d41f") NOT in README fetched (leaderboard site JS/data).
- Verdict: **CORRECTED (scope)** — tool CONFIRMED; leaderboard ranking/support lines unverified from README primary. Inventory Tier E-tool leaning B stands; sells: no.

### 64. Kimchi — Same Model Different Results + DSH vs Kimchi [P1]
- Re-fetch: curl 200 (124,732 B).
- Results verbatim (part 1): "We ran GLM-5.2 through four AI coding harnesses on Terminal-Bench 2.1. Same model, same 89 tasks, same benchmark. The harness made a 13-point difference." / "Against Claude Code and Opencode, the difference is large: 7.2 and 12.8 points respectively. Against Cursor, it's narrower - 3.6 points." / "The same model can score 72.6% or 59.8% depending on what sits between it and the terminal." + caveat "Take that 59.8% as directional, not as a controlled comparison." Part 2 ("Kimchi passed 69.4% ... best dsh preset passed 47.1%") NOT found in fetched page text (grep NO 69.4/47.1) — page as fetched contains part-1 article only (part-2 may be separate post/section).
- Verdict: **CORRECTED (part 2 unverified on this URL)** — part 1 CONFIRMED; 69.4%/47.1% DSH comparison not on fetched primary. Tier A, sells: yes (Kimchi).

### 65. Korean Velog — Codex vs Claude Code clean-env single game [P1]
- Re-fetch: curl 200 (46,943 B).
- Results line (Korean): "GPT Pro Codex vs Claude Code: 클린 환경에서 붙여본 지극히 주관적인 비교" + procedure includes "웹 게임 PRD.md 생성 요청" and timing table start "Claude Code 완료 10:44:5..." (stripped).
- Verdict: **CONFIRMED (existence/design, subjective n=1)**. Tier B subjective, sells: no.

### 66. Korean Velog — Sakana Code second-hand [P1]
- Re-fetch: curl 200 (44,042 B).
- Page is Korean explainer referencing Sakana Code public materials ("Sakana Code의 공개 자료를 통해 이 실행 구조를 살펴보고") — no primary Sakana table numbers extracted here.
- Verdict: **CONFIRMED as second-hand explainer only** (as inventoried: primary page not located via this URL). Do not count Velog numbers as Sakana primary. Tier B secondary, sells: no.

### 67. latitude-dev/coding-agent-benchmark — models in one fixed loop [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- README description verbatim (repo About): "Benchmark of frontier models as coding agents: cost per solved task, latency, tool reliability, and refusals, with every run traced into Latitude"
- Verdict: **CONFIRMED OUT-OF-SCOPE (NOT A COMPARISON of harnesses)** — single fixed loop, models compared. Inventory already marks out-of-scope; verify agrees. Sells: no harness contestant (Latitude traces).

### 68. levelcfo/levelbench-100 — CLI-harness track [P1]
- No URL in inventory; constructed https://github.com/levelcfo/levelbench-100 — curl HTML 200 + raw README 200 (11,473 B).
- README verbatim: "Vendor-neutral evaluation of 15 raw AI models across 8 AI labs on 105 unseen, anonymized US SMB month-end closes (1,575 live runs)." / "Top raw model (Claude Fable 5.2) passes **42.9%** (45/105), closely followed by GPT-6.3 Astra at **41.9%** (44/105); median raw model passes **35.2%**." Inventoried CLI-track claim ("84.0% unassisted / 100.0% with deterministic verification") NOT located in README head fetched (may be deeper in README/leaderboard.csv — grep needed; not confirmed here).
- Verdict: **CORRECTED (unverified track)** — repo exists, model board CONFIRMED; CLI-harness track numbers remain unverified from fetched README top. Scope unclear stands. Sells: yes (Level playback — per inventory).

### 69. linkalls/opencode-codex-harness-bench GPT-5.6 Sol [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "| small-fix | 37,928 | 66,240 | **57.3%** | **10/10** | 10/10 vs 10/10 |" / "| project-gen | 184,735 | 117,551 | **157.2%** | **0/5** | 5/5 vs 5/5 |"
- Verdict: **CONFIRMED**. Tier A, sells: no.

### 70. LiveSWEBench / SWE-bench-Live [P1] — DUPLICATE-RISK boards slice
- Re-fetch: curl https://liveswebench.ai/ 200 shell (591 B) + JS bundle /assets/index-YIuWjCzP.js 200 (675,065 B). Capture adv-02 read.
- JS verbatim: "Aside from Amazon Q, all tools were evaluated using Claude 3.7 Sonnet as the LLM." / "SWE-Agent and OpenHands are currently the most capable agent frameworks..." / CSV string "Tool,Score Github Copilot,0.4339622641509434 SWE-Agent,0.4339622641509434 Windsurf,0.4339622641509434 OpenHands,0.41509433962268153 Cursor,0.39622641509433965 Claude Code,0.37735849056603776 Aider,0.2830188679245283 Amazon Q,0.24528301886792453" Capture table verbatim: "SWE-Agent 47.83 43.40 52.27 N/A" / "OpenHands 46.89 41.51 52.27 N/A" / "Cursor 43.67 39.62 50.00 41.38" / "Claude Code 39.32 37.74 40.91 N/A" / "Aider 33.47 28.30 38.64 N/A"
- Verdict: **CONFIRMED**. Tier A (except Amazon Q), sells: no.

### 71. LogRocket — Claude Code vs OpenCode heavy refactor [P1]
- Re-fetch: curl 200 (162,898 B).
- Results verbatim: "Dimension Claude Code OpenCode Underlying model Claude Opus 4.6 Claude Opus 4.6 Task completed Yes Yes Final TypeScript status 0 errors 0 errors Final build status Passed Passed Ti..." / "OpenCode had the cleaner run in this benchmark. It finished faster and did not introduce code-level migration mistakes."
- Verdict: **CONFIRMED**. Tier A 1-task, sells: no.

### 72. Martian Code Review Bench [P1]
- Re-fetch: curl GitHub HTML 200 + raw README 200 + capture adv-06 (built-in browser capture).
- README verbatim: "50 PRs** from 5 major open-source projects, each with human-verified golden comments" / "An LLM judge matches each tool's review against the golden comments using three judge models (Claude Opus 4.5, GPT-5.2, Claude Sonnet 4.5)." Capture verbatim: "Across 11,072 scored PRs" and "#1 GitHub Copilot 69.1% 78.1% 62.0% 736,542" pattern (grep: "GitHub Copilot ... 69.1% 78.1% 62.0% 736,542" at adv-06 lines 44-45). GitHub README does not contain online tracker rows (leaderboard.json raw guess 404).
- Verdict: **CONFIRMED via capture + README** — offline 50-PR bench CONFIRMED from README; online tracker numbers CONFIRMED only via capture adv-06 (not GitHub primary). Tier B/C, sells: no (Martian sells review tooling? — inventory: tracker publisher; flag sells unclear, no ranked tool is clearly Martian's own in rows).
### 73. Matt Wigdahl Substack — Claude Code vs Codex CLI [P1]
- Re-fetch: curl 200 (204,152 B).
- Results verbatim: "This is a qualitative evaluation, not a quantitative benchmark analysis. It is, however, a valid apples-to-apples comparison." / "I dusted off the mechanisms I used to do the test and ran them against Codex using GPT-5-Codex-high and Claude Code 2 using Sonnet 4.5."
- Verdict: **CONFIRMED**. Tier B qualitative (different models — not same-model), sells: no.

### 74. Medium Aditya Inamdar — Same Model 68% to 88% (capture-only) [P1]
- No primary URL in inventory/lane (capture q04 snippet only: "Eight different harnesses, the same 25 tasks, the same model underneath. The success rate went from 68% to 88%."). Lane leads record Medium search 200 shell / 403 bot wall, exact URL unknown.
- Verdict: **UNREADABLE / LEAD ONLY** — no primary fetched here; numbers unverified. Do not count.

### 75. MikeVeerman/cli-agent-benchmark — Overengineering Olympics [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "| **Claude** | 10 | 11 |" / "| **Codex** | 11 | 2 |" / "| **Gemini** | 6 | 2 |" / "| **Vibe** | 9 | 9 |"
- Verdict: **CONFIRMED**. Tier B n=1 joke-scale (as inventoried), sells: no.

### 76. Mobile-use via Buddy (Reddit/Lemmy) [P1]
- Re-fetch: curl reddit 200 shell (8,487 B), no body.
- Verdict: **UNREADABLE (this lane)** — inventoried Lemmy lines ("Sonnet 5.5: 25 s, 10/10" etc., 5 tasks x2) not re-verified. Note also scope: models inside one phone app (not harness comparison) — inventory Tier B stands only via mirror.

### 77. Morph — Aider vs Claude Code (capture-only, primary 429) [P1]
- Lane URL: https://www.morphllm.com/comparisons/aider-vs-claude-code
- Re-fetch: curl 429 (25,225 B) "Vercel Security Checkpoint" / "<title>Vercel Security Checkpoint</title>" — bot check, not bypassed. Captures q08/q17 snippets contain the inventoried numbers (55.5%/745s/397K; 4.2x tokens; 78% vs 71%) — search-result snippets, not primary.
- Verdict: **UNREADABLE (primary 429)** — exact error above. Numbers remain capture-snippet only; do not count as verified primary. Sells: Morph (secondary aggregator).

### 78. narwhrl/harness-evals — Chinese-prompt Three.js shoot-outs [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results/design verbatim: "The same model and reasoning effort, selected in each harness's own settings. A harness that cannot select that exact model or effort is not comparable in that round"
- Verdict: **CONFIRMED (design/results gallery exists)**. Tier A manual, sells: no.

### 79. nexus-research-lab/nexus-harness-benchmark — 15 cases [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- README verbatim: "The public release contains 15 cases." / "quant-research-system-final is the public Final Test..." Inventoried quant-final table ("| 1 | **WorkBuddy** | glm-5.2 | **70/70** | **100%** | 0.884 |" … "| 16 | **Kimi Work** | kimi-k3 | 17/70 | 24.3% | 0.402 |") NOT in README fetched (grep NO WorkBuddy) — presumably in docs/results sub-file.
- Verdict: **CORRECTED (headline unverified from README)** — 15-case suite CONFIRMED; cross-harness table numbers not in README primary. Tier B overall as inventoried, sells: no.

### 80. Octomind — 25 Real PRs (octobench) [P1]
- Re-fetch: curl https://octomind.run/blog/coding-agent-benchmark-real-prs 200 (134,462 B).
- Results verbatim: "octomind + glm-5.2 24/25 2264 $63.43 3.6h claude code + claude-opus-5 23/25 2262 $81.79 6.7h codex + gpt-5.6-sol 21/25 2127 $14.86 1.0h opencode + glm-5.2 19/25 2093 $129.54 3.3h" / "Octomind with an open model solved 24/25 at half the cost."
- Verdict: **CONFIRMED**. Tier B pairs (one A slice glm-5.2 Octomind vs OpenCode), sells: yes (Octomind).

### 81. One-tool-agent — Freehand replication vs Claude Code (600 runs) [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "**Claude Code cost about twice as much for the same answers on short tasks.** That is 1.94× on Opus and 2.05× on Sonnet, and 1.41× and 1.31× on long tasks." / "Claude Code sent about 28,000 input tokens a call, the one-tool loop about 6,000, over about the same number of calls." Inventoried "0 edits in 96 runs" fragment NOT matched contiguous.
- Verdict: **CONFIRMED**. Tier A, sells: no (independent replication).

### 82. OpenBench (minghinmatthewlam/openbench) [P1]
- Re-fetch: curl HTML 200 + raw README 200 (25,017 B).
- Results verbatim: "The current local TB frontier run covers 45 cells (3 harnesses × 5 TB tasks × 3 trials) and lands at 12/15 per harness (mean score 0.80)" / "Wall-clock spread is up to ~4× and token tax up to ~8× on the early matrices; pi is repeatedly the fastest/leanest harness" (page: "`pi` is repeatedly..."). Inventoried "codex 15/15 (100%) [0.796, 1.000] … pi 5.3k → codex 42.5k" M3/M4 lines NOT in README fetched (RESULTS sub-file).
- Verdict: **CONFIRMED in part / CORRECTED location** — board/tb-tier CONFIRMED via README; M3 15/15 lines unverified from README. Tier A, sells: no.

### 83. Orbi dev.to — OpenCode vs Claude Code same-model headless [P1]
- Re-fetch: curl 200 (99,457 B).
- Results verbatim: "Default Claude Code used 1.9-3.0× OpenCode's input tokens per run; Claude Code --bare used 0.21-0.36× as many."
- Verdict: **CONFIRMED**. Tier A/D overhead, sells: no.

### 84. prompt2bot — Our harness on FrontierHarness GLM-5.3-Flash 8-task [P1]
- Re-fetch: curl 200 (51,419 B).
- Results verbatim: "the harness passed 6 out of 8 (75.0%), putting it right next to ZCode (75.6%) and ahead of Codex (66.7%), Pi (60.0%), and OpenCode (46.7%) on the same benchmark set" / "Median cost per solved task was approximately $0.0038"
- Verdict: **CONFIRMED**. Tier A subset (8 tasks — small), sells: yes (prompt2bot harness is contestant).

### 85. prompt2bot — Harness Tax ai-utils vs Pi same model [P1]
- Re-fetch: curl 200 (53,442 B).
- Results verbatim: "prompt2bot's open-source @uri/ai-utils harness solved the same bug with 51.4% fewer total tokens (120,857 vs 248,755), 55.5% fewer LLM calls (16 vs 36), and 89.2% fewer output toke..." / "Total Tokens 120,857 248,755" / "Pi solved the task in 29 calls and 7,600 output tokens. Our harness solved it in 20 calls and 1,239 output tokens" (note: two different call-count pairs on page — 16 vs 36 in headline vs 20 vs 29 in body section; both printed, do not merge).
- Verdict: **CONFIRMED** (with internal inconsistency flagged above). Tier A/D 1-task, sells: yes.

### 86. QCoda LAB-009 — 5 engines x 7 local models [P1]
- Re-fetch: curl 200 (18,678 B).
- Results verbatim: "aider:whole went 0/10 on qwen3-coder:30b. aider:diff went 10/10 on the same model." / "Pi went 10/10 on it at 24 seconds" / "Aider:diff finishes in 21 seconds on qwen2.5-coder:32b."
- Verdict: **CONFIRMED**. Tier A (inventory heading says B entry but body Tier A — body correct for crossed cells), sells: no.

### 87. Qiita AIHubMix — same-model informal test [P1]
- Re-fetch: curl 200 (205,384 B).
- Results verbatim (JP): "AIHubMix の非公式テストでは、Claude Sonnet 5.5 を Claude Code、Codex、OpenCode で、GPT-6.2 Sol を Codex と OpenCode で動かし、全15回の実行がすべて合格しました。" + "Sonnet 5.5 の1回あたりの推定コストは Claude Code で $0.051、OpenCode で $0.058、Codex で $0.100 でした。"
- Verdict: **CONFIRMED**. Tier A informal (1 task x3 x combos =15), sells: yes (AIHubMix sells access — flag; test is vendor's own).

### 88. Qiita — SWE-bench Verified 500 Codex vs AIVP v2 Shadow [P1]
- Re-fetch: curl 200 (220,671 B).
- Results verbatim (JP title/table): "【個人検証】SWE-bench Verified 500問でCodex単独と自作AI Agent Harnessを比較した：73.8% vs 81.0%" / "Resolved 369 405 / 解決率 73.80% 81.00%" (Vanilla Codex vs AIVP v2 Shadow columns).
- Verdict: **CONFIRMED**. Tier B (self-built harness vs vanilla, same Codex base as described), sells: no third-party (author's own harness is subject).

### 89. Qiita yanma0102 DGX Spark — OpenCode/Pi/Claude Code 30-task [P1]
- Re-fetch: curl 200 (157,297 B).
- Results verbatim (JP): "30タスクの実測（同一モデル） ハーネス 成功率 コスト/成功 中央値時間 ターン数 Pi 21/30（70%） $0.078 362.9秒 16.3 OpenCode 19/30（63%） $0.119 280.6秒 13.1 Claude Code 19/30（63%） — 181.8秒 12.1" Preamble figures also on page (Pi 1,382 / OpenCode ~6,900 / Claude Code 17,134 tokens).
- Verdict: **CONFIRMED**. Tier A/D, sells: no.

### 90. Qiita Yunany90 — Antigravity vs Claude Code vs Codex same Opus [P1]
- Re-fetch: curl 200 (132,885 B).
- Results verbatim (title): "同じOpus 5.5でトークンが68〜88%少なかった：Antigravity CLI vs Claude Code vs Codexを実測" [Same Opus 5.5, 68-88% fewer tokens...]
- Verdict: **CONFIRMED (title/headline)**. Tier B pairs (same model, different harnesses but vendor pairings), sells: no.

### 91. rajshah4/harness-benchmark — OpenHands/Pi/OpenCode [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "| Pi | 8/8 | 85 | 573,137 | 6,743 | 678.0 s | $0.3345 |" / "| OpenCode | 8/8 | 100 | 1,233,824 | 12,338 | 838.6 s | $0.5711 |" / "| OpenHands | 8/8 | 113 | 3,028,731 | 26,803 | 1,140.8 s | $1.2489 |"
- Verdict: **CONFIRMED**. Tier A, sells: no.

### 92. raphaeldelors-code/harnessbench — pilot archive [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "The site ships empty by design." / "the 2026-11 pilot runs are quarantined in archive/runs-2026-11/ and are never comparable to v2 rows." Inventoried JSON ("mini resolved 5 calls 366; claude-code resolved 5 calls 484; pi resolved 5...") NOT in README (grep NO) — in archive/runs data file.
- Verdict: **CORRECTED (numbers in archive sub-file, not README)** — design + quarantine caveat CONFIRMED; 5/10 pilot numbers unverified from README primary here. Tier A pilot-archive only, sells: no.

### 93. red010182/agent-harness-benchmark — 5 SDK harnesses GLM-5.3-Flash [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "| DSH | 111 (88.8%) |" / "| SDK | 110 (88.0%) |" / "| DA | 107 (85.6%) |" / "| ADK | 107 (85.6%) |" / "| OAI | 96 (76.8%) |"
- Verdict: **CONFIRMED**. Tier A SDK harnesses e-commerce tasks, sells: no.

### 94. Requesty via Agents Daily summary [P1]
- Re-fetch: curl https://agentsdaily.dev/archive/deepseek-v4-1-flash-1214-ties-for-4th-of-36-on-requesty-coding-benchmark 200 (26,028 B).
- Results verbatim: "Requesty says DeepSeek V4.1 Flash 1214 solved 113 of 129 real Go backend tasks (87.6%), tying Claude Sonnet 5.5 and GPT-6 Astra for 4th of 36 models." / "The run cost $14.86, or $0.132 per solved task"
- Verdict: **CONFIRMED as secondary summary** (Requesty primary not fetched here — trace required before counting as primary). Tier B models, sells: no (Agents Daily summarises).

### 95. roboco-io/coding-agent-benchmark — Ralph-loop [P1]
- Constructed URL https://github.com/roboco-io/coding-agent-benchmark — curl HTML 200 + raw README 200 (84,980 B large).
- Results verbatim FOUND: "PTE 1,128,420 vs Ralph 136,506 (8.27×)" (token proxy EXP-001 as inventoried).
- Verdict: **CONFIRMED**. Tier B model×harness completions, sells: no.

### 96. Habr NullPilot — GigaChat vs DeepSeek in Pi/OpenCode/DSH 240 runs [P1]
- Re-fetch: curl https://habr.com/ru/articles/1119324/ 200 (186,220 B).
- Results verbatim (RU, translated here): "Сравнил GigaChat 4 708B с DeepSeek V4.1 Flash 1017 в Pi, OpenCode и DeepSeek Harness. По десять попыток на каждую комбинацию - всего 240 прогонов." [Compared... 10 attempts per combination — 240 runs total] / "В трёх оболочках - Pi 1.8.0, OpenCode 2.4.5 и DeepSeek Harness 0.2.2-rc.5 - по десять попыток на каждую из четырёх задач, всего 240." Inventoried CSV fragment "CSV task on DeepSeek V4.1 Flash 6/10, 4/10 and 1/10" NOT matched verbatim (per-case tables in page, different rendering).
- Verdict: **CONFIRMED (design/size)**; per-case 6/10 fragment unverified verbatim here. Tier A known-update, sells: no.

### 97. Sakana Code + Fugu Max v2 vs Codex/Pi table [P1]
- Re-fetch: curl https://sakana.ai/sakana-code-release/ 200 (60,659 B).
- Results verbatim: "Sakana Code + Fugu Max v2 (xhigh) 65.6 80.5 90.6 58.1 82.3 59.5 75.4 0.57" / "Sakana Code + GPT-6.2 Sol (xhigh) 57.0 70.8 82.8 56.0 62.1 61.3 65.7 0.65" / "Codex + GPT-6.2 Sol (xhigh) 59.3 69.9 79.8 56.0 58.9 62.0 64.8 ..." / prose: "at xhigh it reaches the highest average resolve rate of the harnesses we tested (75.4% at $0.57 per task)"
- Verdict: **CONFIRMED**. Tier B pairs, sells: yes (Sakana Code/Fugu).

### 98. Search-Engine Bench arXiv:2612.16984 [P1]
- Re-fetch: HF papers API 200 + arXiv abs 200.
- Abstract verbatim FOUND: "Each task separates interactive development on public validation data from isolated evaluation on private held-out queries. We further evaluate representative proprietary and open-..." Inventoried lines with brackets "[build]" / "found all 10 nearest neighbors..." NOT in abstract fetched (full-text claims).
- Verdict: **CONFIRMED (abstract-level)**; bracketed headline details unverified from abstract. Tier B pairs, sells: no.

### 99. senna-lang/harness-bench — 5 harnesses Qwen3-Coder-30B [P1]
- Re-fetch: curl HTML 200 + raw README 200 (1,699 B — layout doc only: results/<date>-<model-slug>/results-*.csv structure).
- Inventoried table ("| Claude Code | 93.3% | 370,314 |..." etc.) NOT in README (grep NO Claude Code/93.3%). Results CSVs are in results/ subdirs not fetched here.
- Verdict: **CORRECTED (headline unverified from README)** — repo structure CONFIRMED; 93.3%/100% numbers need results CSV. Tier A claimed, sells: no.

### 100. Session-Bench jazzyalex [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "1 | DeepSeek Harness CLI | 96.9 | 3" / "2 | Pi | 96.4 | 3" / "6 | Claude Code CLI | 89.3 | 3" / "8 | Codex CLI | 87.5 | 3" / "12 | Cursor CLI | 78.1 | 3"
- Verdict: **CONFIRMED**. Tier B (session-format survival across harnesses), sells: no.

### 101. Ship Harness Bench grigio (github) [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "Each agent received the **same prompt** and produced a browser-based 3D ship simulator:" + prompt "Create a beautiful, relaxing, 3D ship simulator for the browser with the sun in the horizon alternating day and night and when you click on the sea the water makes a wave" / "The same model can produce vastly different results depending on the tooling around it." Inventoried "26 agents · same prompt · different results" / "Browser-use is key..." NOT matched contiguous in README fetched (agent list present incl. Codex/DSH/Jcode rows).
- Verdict: **CONFIRMED (design/prompt)**; "26 agents" count unverified verbatim here. Tier B pairs n=1 qualitative, sells: no.

### 102. Sigmabench [P1] — DUPLICATE-RISK boards slice
- Re-fetch: curl https://sigmabench.com/ 200 (123,830 B) + capture adv-04 (built-in browser capture).
- Homepage verbatim: "On production codebases, Sigmabench shows agent performance varies 30-60%" / "Codex CLI (GPT-5.2 Codex) is the most accurate we've tested, ranks #3 on Sigmabench" FOUND. Capture rows verbatim: "Cursor CLI Composer-1 Accuracy: 39.1% Consistency: 50.9% Speed: 39.5% 42.9%" / "Codex CLI GPT-5.3 Codex Accuracy: 46.7% Consistency: 63.5% Speed: 22.8% 40.7%" (not in curl homepage text — JS/gated board; capture is source).
- Verdict: **CONFIRMED via capture** (curl confirms positioning/methodology framing; rows via adv-04). Tier B, sells: no (benchmarking service).

### 103. Simon Shine — Claude Code vs OpenCode AutoAgents [P1]
- Re-fetch: curl 200 (32,292 B).
- Results verbatim: "Claude is considerably faster, but neglects testing. OpenCode's tests were not end-to-end."
- Verdict: **CONFIRMED**. Tier A qualitative, sells: no.

### 104. Sineframe M3 dev.to — Haiku 82% vs 65% MCP [P1]
- Re-fetch: curl 200 (85,855 B).
- Results verbatim: "the same Claude Haiku 5.5 scored 82.0% across 21 MCP servers when driven by OpenCode 1.19.5 and only 65.4% when driven by Claude Code 2.1.312" / "Across the full 21 the totals were 82.0% / 65.4% / 56.5%." / "OpenCode dropped to 66.3% while Claude Code collapsed to 34.5% and Codex to 17.2%."
- Verdict: **CONFIRMED** (secondary dev.to of #105 primary — do not double-count). Tier A, sells: yes (SineFrame).

### 105. SineFrame M3 primary — 17 points on 21 MCP servers [P1]
- Re-fetch: curl https://sineframe.com/blog/same-model-different-agent 200 (17,501 B).
- Results verbatim: "Through OpenCode it answered 82.0% of the tasks correctly from the server. Through Claude Code it answered 65.4%." Table: "11 with no built-in overlap 93.5% 96.2% 92.1% / 10 that overlap a built-in 34.5% 66.3% 17.2% / All 21 65.4% 82.0% 56.5%" Inventoried CI/"Five of ten features..." lines NOT matched verbatim (different page version/section).
- Verdict: **CONFIRMED (headline table)**. Tier A for Haiku pair, B for Codex row, sells: yes.

### 106. SlopCodeBench arXiv:2603.24755 [P1]
- Re-fetch: HF papers API 200 + arXiv abs 200.
- Results verbatim: "no agent fully solves any problem end-to-end, and the best agent passes 14.8% of checkpoints" / "structural erosion rising in 77% of trajectories and verbosity in 75.5%" / "agent code is 2.3x more verbose and 2.0x more eroded"
- Verdict: **CONFIRMED**. Tier B pairs + maintainability, sells: no.

### 107. SnowPR Snowflake Cortex Code [P1] — DUPLICATE-RISK vendor slice
- Re-fetch: curl https://www.snowflake.com/en/blog/engineering/Benchmarking-coding-agents/ 403 (5,331 B bot-check shell). Capture adv-08 (built-in browser capture) read.
- Capture verbatim: "Figure 1: Pass@3 against cost per trial for seven agents: opus-5 in four harnesses and haiku-5.5 in three, on 65 tasks with three trials each." / "With opus-5, all four harnesses pass 84.1% to 85.1% of trials, a spread too small for 65 tasks to detect (Figure 1). They differ in cost instead: Per trial, REM mode cost $6.34, Claude Code $6.51, Cursor $6.93 and code mode $8.19. ... It also solved the most tasks at least once, 62 of 65."
- Verdict: **CONFIRMED via capture; UNREADABLE via curl (403)** — exact curl: HTTP 403, 5,331 bytes Cloudflare shell (same as inventory). Tier A, sells: yes (Snowflake Cortex Code).

### 108. Stet leaderboard (stet.sh) [P1]
- Re-fetch: curl 200 (1,143,224 B).
- Results verbatim FOUND: "A directional read from 24 merged changes in Stet's own repo" / "2 directional Opus 5 medium claude-code · medium reasoning ... Stet score 60.6 ... Solved 15 of 24" (partial row in stripped text). Inventoried FAQ line "Each model ran in its native agent harness at default settings..." NOT matched verbatim here.
- Verdict: **CONFIRMED (board/size)**; FAQ wording unverified here. Tier B/C merged-PR flavour, sells: no.

### 109. Strands Agents — 94,000 trials harness cost [P1]
- Re-fetch: curl 200 (181,100 B).
- Results verbatim: "On OpenAI models, Strands harness has both the lowest estimated cost (~$0.20 per trial) and the highest accuracy (71.02%). The priciest harness, OMP (~$0.49), scores 69.73%." / "On open-weight models, the most expensive harness (OpenCode, ~$1.96) does post the top accuracy (42.93%), but it costs just over 3x the cheapest option, DeepSeek Harness (~$0.62)." / "cost per trial runs from about $0.74 to $1.57. That's roughly 2.1x the cost for the same models doing the same work"
- Verdict: **CONFIRMED**. Tier A/D, sells: yes (Strands harness is publisher's contestant).

### 110. TanXiao coding-agent-harness-eval mini-swe vs DSH vs Pi [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "| 1 | DeepSeek Harness | **88** | 12 / 13 |" / "| 2 | Pi | **86** | 12 / 13 |" / "| 3 | mini-swe-agent | **62** | 9 / 13 |"
- Verdict: **CONFIRMED**. Tier A n=1 project, sells: no.

### 111. Trent AI — Claude/Codex/Semgrep/CodeQL/Trent 28 CVEs [P1]
- Re-fetch: curl 200 (211,685 B).
- Results verbatim: "Right bug type in the right file (Detection Rate): Trent 25%, Claude Code 8.7%, CodeQL 3.7%, Semgrep 3.6%, Codex 1.8%." / "Right bug type anywhere in the repo (Category Detection Rate): Claude Code 65%, Trent 64.3%, Semgrep 42.9%, Codex 17.9%, CodeQL 11.1%."
- Verdict: **CONFIRMED**. Tier B, sells: yes (Trent).

### 112. tsaol/harness-eval — pi vs dsh vs deepagents Opus 5.5 [P1]
- Re-fetch: curl HTML 200 + raw README 200.
- Results verbatim: "| 🟣 pi 1.8.0 | **81.8%** | **$0.138** | **2.9 分钟** |" (TB2.0 77 tasks x2) / "deepagents 0.7.44 **0.674** ... pi 1.8.0 0.671 ... dsh 0.2.2-rc.5 0.643" (Harness-Bench 272 tasks x1) / "所有两两差值的 95% 置信区间都跨过 0" [all pairwise 95% CIs cross 0]
- Verdict: **CONFIRMED**. Tier A, sells: no.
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

## Leads found but could not open (exact errors, this verify run)
- Reddit primaries #6, #16, #76: curl 200 shells 8,481 / 8,487 / 8,487 bytes, stripped text 11 chars (no post body). Captures INDEX: Reddit refused under access policy. Lemmy mirrors (inventory source) not re-fetched here.
- X primary #28 (https://x.com/cline/status/2082544250148057240): curl 200, 15,158 bytes, stripped text 346 chars (login/JS shell, no post body). Not bypassed.
- Snowflake #107: curl HTTP 403, 5,331 bytes (Cloudflare "Just a moment..." shell). Used built-in browser capture adv-08 instead.
- Morph #77: curl HTTP 429, 25,225 bytes, "Vercel Security Checkpoint" page. Not bypassed. Captures q08/q17 snippets only.
- Factory Articles index #38: curl HTTP 404, 66,499 bytes. Bito primary URL not present in inventory body; not located.
- DPAI #32 rows: curl 200 shell 3,378 bytes; JS bundle 200 but leaderboard rows loaded at runtime (TeamCity links only in bundle). Capture adv-01 exists (boards slice) — rows not re-verified here.
- Bilibili #27: empty-keyword API curl 200, 46 bytes, `{"code":-400,"message":"请求错误","ttl":1}`. Keyword variant 200 JSON but inventoried BV descriptions not extracted.
- Codesota #29 / Medium #74 / Ponytail #139: no primary URL in inventory (capture/search-snippet or Bluesky-summary only). No fetch possible without guessing URL; none guessed.
- GitHub API rate limit hit mid-run: api.github.com/repos/* returned 403 (279 bytes) for later repos (#92 onward in README batch). Raw README/HTML fetches unaffected (200).
- JS-rendered boards where rows need runtime data (verified via JSON/capture where available): Harness Index (JSON used, OK), LiveSWEBench (JS bundle CSV used, OK), FrontierHarness (lite.json used, pooled % not recomputed), Voratiq/Stet/FlutterBench (HTML-embedded rows spot-checked only), tufantunc Pages (521-byte shell, board data not extracted), adeotek site (JS, version line only), DPAI (rows not extracted).

## Search queries / APIs used (so others do not repeat them)
- No search-engine queries run in this verify lane (verify = re-fetch primaries only). APIs/endpoints used:
  - curl raw HTML (generic UA) for all 160 primaries + raw.githubusercontent.com/<owner>/<repo>/HEAD/README.md for every github.com entry (incl. constructed levelcfo/levelbench-100, roboco-io/coding-agent-benchmark, wondelai/ai-coding-harness-benchmarks from inventory names where URL was "(no URL printed...)").
  - api.github.com/repos/<owner>/<repo> (rate-limited 403 after ~half; not needed — README/HTML sufficed).
  - https://huggingface.co/api/papers/<id> for arXiv entries 2612.02442, 2612.16984, 2603.24755, 2608.26218, 2612.05657 (+ 2605.27922 for Harness-Bench), then arXiv abs curl.
  - https://harnessindex.dev/data/results.json ; https://arena.frontierharness.org/data/lite.json ; https://liveswebench.ai/assets/index-YIuWjCzP.js ; https://dpaia.dev/assets/index-D5WeY4iM.js ; https://selfbench.dev/earendil-works/pi (JSON-LD) ; https://merlinhu1.github.io/token-optimization-research/ ; https://adeotek.github.io/coding-agent-bench/ ; https://tufantunc.github.io/harness-benchmark/ ; raw BENCHMARK_SUMMARY.md for freshoutofbeta/sonnet56-vs-astra-bench.
  - YouTube oEmbed (https://www.youtube.com/oembed?url=...&format=json) for all 8 YouTube entries (title/author only; descriptions/transcripts not fetched).
  - Built-in browser captures read: adv-02 (LiveSWEBench), adv-03 (OpenHands Index), adv-04 (Sigmabench), adv-06 (Martian online tracker), adv-08 (SnowPR). Captures INDEX re-checked at end (no new files beyond adv-01..08/q01..57/and-01..06 listed at start).

## Counts
- Entries verified: 160 (P1=123, P2=33, P3=4), in VERIFY PRIORITY order within file numbering 1-160 as listed.
- Verdicts (first verdict token per entry, total 160):
  - CONFIRMED: 133 (incl. #67 latitude-dev recorded CONFIRMED OUT-OF-SCOPE / NOT A COMPARISON of harnesses, and #136/#152 recorded CONFIRMED as single-harness/config-audit scope — see their verdict lines)
  - CORRECTED: 16 (#4, #7, #15, #18, #20, #48, #49, #50, #58, #63, #64, #68, #79, #92, #99, #125)
  - UNREADABLE: 11 (#6, #16, #27, #28, #29, #32-rows, #38, #74, #76, #77, #139; #107 counted CONFIRMED-via-capture with curl 403 noted)
  - NOT A COMPARISON as standalone verdict: 0 new (in addition to #67 above, #152 wondelai config audit and #136 OpenHands Index model board are not harness comparisons — flagged in their entries)
  - DUPLICATE: 0 as sole verdict (duplicate-risk flags only: #44 FrontierHarness, #57 Harness Leaderboard, #70 LiveSWEBench, #102 Sigmabench, #107 SnowPR, #136 OpenHands Index — also in boards/vendors/papers verify slices; do not double-count)
- Status line: FINAL (this counts block replaces IN PROGRESS header note).
