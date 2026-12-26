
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
