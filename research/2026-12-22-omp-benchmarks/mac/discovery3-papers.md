# L8 Discovery-3 (papers lane) — arXiv full-text backlog + citations of MiniMax 2612.13801 / SoL-Pi 2609.20519

Lane L8, read-only research, 2026-12-22/23 (all reads this date unless a source date is quoted).
Identity: Pi = Mario Zechner's coding agent (earendil-works/pi, formerly badlogic/pi-mono, pi.dev).
OMP = Oh My Pi (can1357/oh-my-pi, omp.sh, Stencil Labs). Ignored per brief: seandavi/pi-freehand,
Inflection Pi, Raspberry Pi, oh-my-opencode.
Prior lane read first: `discovery2-code.md` §(b) (L7: arXiv API `all:"agent harness" AND all:"Pi"` = 19 results;
9 fetched/grepped, 10 not fetched; SoL-Pi 2609.20519 = second OMP-evaluating paper; MiniMax 2612.13801 full-text only).
Every number below is quoted from the raw source line shown; how each source was read is stated
(curl raw HTML / arXiv API / Semantic Scholar API / PDF via pdftotext / built-in browser capture).
Conflicts are recorded as conflicts. No number is inferred from a page not read.

**Built-in browser captures checked before finishing:** `captures/` listed (`fh-api-summary.json`,
`frontierharness.txt`, `harness-leaderboard.txt`, `l6-*.txt`, `l6-INDEX.txt`). Grep for
`2612.13801|2609.20519|SoL-Pi|arXiv` (case-insensitive) hit only:
- `captures/harness-leaderboard.txt:1341`: "This follows arXiv 2610.04433, which found on SWE-bench Verified that swapping the harness flips as many tasks as re-running it." — a different arXiv id, not 2612.13801/2609.20519, and no citing-paper list.
- MiniMax Code *harness* leaderboard rows (e.g. `captures/frontierharness.txt:17` "MiniMax Code 56.8%", `captures/harness-leaderboard.txt:88` "MiniMax Code") — harness-name mentions, not citations of the MiniMax paper.
No capture file lists papers citing 2612.13801 or 2609.20519. No number below is sourced from a capture;
the one capture-cited fact is that absence. (`captures/fh-api-summary.json` is the FrontierHarness API summary already used by other lanes.)

**New findings in this lane (summary):**

1. Re-run of L7's broad query still returns **19** (`<opensearch:totalResults>19</opensearch:totalResults>`).
   The 10 IDs L7 did not fetch are listed in §1 and were all fetched. **Nine are "checked, 0 hits"**
   for OMP-as-harness. The tenth, **arXiv:2612.29384 (Self-Induced Livelock…)**, contains exactly one
   `can1357/oh-my-pi` string — an issue-count row in a 20-repo corpus table, **not a benchmark evaluation of OMP**
   (OMP is not among its six experimentally tested harnesses). See §1.1.
2. arXiv API citation-string searches: `all:"2612.13801"` = 0, `all:"2609.20519"` = 0,
   `all:"SoL-Pi"` = 2 (2609.20519 itself + 2611.16627 Folio, fetched: 0 hits),
   `all:"MiniMax Code" AND all:harness` = 1 (2612.13801 itself). See §2.
3. Semantic Scholar citations for **SoL-Pi 2609.20519 succeeded (21 citing papers, 18 with arXiv ids + 3 without)**;
   all 18 arXiv citing papers were fetched full-text. **One hit:** arXiv:2612.11850, whose authors' own agent
   `puq code` "is a fork of oh-my-pi (OMP)" — but the paper benchmarks **puq code (the fork), not stock OMP**,
   against Claude Code / Codex CLI / others, with no Pi row. Recorded as OMP-derived-harness, not a stock-OMP evaluation. See §2.1.
   Semantic Scholar citations for **MiniMax 2612.13801 failed with HTTP 429 on every try** (exact body in §4) — its citing set is **unread**, not empty.
4. **Bottom line: no new paper that evaluates stock OMP next to Pi / Claude Code / Codex was found in this lane.**
   The two previously known OMP-evaluating papers (MiniMax 2612.13801, SoL-Pi 2609.20519) remain the only ones.
   2612.11850 is a new OMP-*fork* evaluation (puq code); 2612.29384 is a new OMP *mention* (issue corpus only).

---

## 1. Re-run: arXiv API `all:"agent harness" AND all:"Pi"` (max_results=50)

Read via curl raw: `https://export.arxiv.org/api/query?search_query=all:%22agent%20harness%22%20AND%20all:%22Pi%22&start=0&max_results=50`
→ HTTP 200, `<opensearch:totalResults>19</opensearch:totalResults>`, feed `<updated>2026-12-22T14:37:21Z</updated>`.
All 19 IDs with titles (arXiv API `id` + `title` + `published`, verbatim):

| # | arXiv ID | Published | Title (arXiv API) | L7/L8 full-text status |
|---|---|---|---|---|
| 1 | 2609.20519v1 | 2026-09-17 | SoL-Pi: Recursively Scaling Auto-Research Loops for Efficient Agent Harness | L7 fetched (2 hits, §B1 of discovery2) |
| 2 | 2611.40368v2 | 2026-11-30 | Everything Is a Commit: git-harness, a Git-Native Coding Agent Harness | L7 fetched, 0 hits |
| 3 | 2608.23953v1 | 2026-08-25 | The Empire, Long Divided, Must Unite: Architectural Convergence in Three LLM Agent Harnesses | L7 fetched, 0 hits |
| 4 | 2612.20556v1 | 2026-12-13 | vHarness: Formally Verifying AI Agent Harnesses via a Microkernel Architecture | **L8 fetched, 0 hits** |
| 5 | 2609.34649v1 | 2026-09-28 | Beyond Skill Evolution: Self-Evolving Context Management Policies for Long-Horizon Agent Harnesses | L7 fetched, 0 hits |
| 6 | 2612.02442v2 | 2026-12-01 | Freehand: The Bitter Lesson Comes to Agent Harnesses | **L8 fetched, 0 hits** |
| 7 | 2611.12300v1 | 2026-11-09 | Reconfigurable Action Theories: A Formal Foundation for Dynamically Composable Agent Harnesses | **L8 fetched, 0 hits** |
| 8 | 2612.13684v1 | 2026-12-08 | AmphionLive: An Open-Source Full-Duplex Voice Interaction Agent | **L8 fetched, 0 hits** |
| 9 | 2607.25890v1 | 2026-07-28 | Distributing Security Controls Through Harness Engineering | **L8 fetched, 0 hits** |
| 10 | 2611.03223v1 | 2026-11-02 | Do Agents Still Follow the Rules? Benchmarking Rule Compliance under Agent Context Compaction | **L8 fetched, 0 hits** |
| 11 | 2612.29384v1 | 2026-12-17 | Self-Induced Livelock in LLM Agent Harnesses | **L8 fetched, 1 mention — see §1.1 (not an OMP evaluation)** |
| 12 | 2605.24220v1 | 2026-05-22 | Polar: Agentic RL on Any Harness at Scale | L7 fetched, 0 hits |
| 13 | 2612.05657v1 | 2026-12-03 | HarnessTax: How Much Does the Harness Matter for Coding Agents? | L7 fetched, 0 hits |
| 14 | 2611.38421v2 | 2026-11-28 | Wait... what was I doing? How Context Compaction Methods Shape a Coding Agent's Task Continuity | L7 fetched, 0 hits |
| 15 | 2610.00084v1 | 2026-09-07 | Scientific Agents: Evaluating Profession-Specific System Prompts on Scientific Tasks | **L8 fetched, 0 hits** |
| 16 | 2611.00463v1 | 2026-10-30 | Exo: An Architecture for Self-Improving Systems at Runtime | **L8 fetched, 0 hits** |
| 17 | 2610.38095v1 | 2026-10-28 | Nemotron 3.5 Super and Lightning: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Models for Agentic AI | **L8 fetched, 0 hits** |
| 18 | 2610.35616v1 | 2026-10-26 | Hierarchical Skill Evolution for Coding Agent | L7 fetched, 0 hits |
| 19 | 2609.01481v1 | 2026-09-01 | Harness-of-Harness: Multi-Day Autonomous Software Development with Continual Improvement | L7 fetched, 0 hits |

L8 fetch method for the 10 unfetched IDs (rows 4,6,7,8,9,10,11,15,16,17): `curl https://arxiv.org/html/<id>v1`
(all HTTP 200; sizes 95,152–1,270,029 B) **and** `curl https://arxiv.org/pdf/<id>v1` + `pdftotext -layout`
(PDF sizes 229,564–3,628,821 B), spaced ≥3 s apart; the 2612.29384 hit was then verified in **both** HTML and PDF text.
Read-success note recorded honestly: the initial fetch script's HTML/PDF heuristic fell back to PDF for all 10
(`PDF_FALLBACK … html_code=200 … pdf_code=200`), and HTML-stripped text was generated/checked afterwards for all 10 —
HTML and PDF agree (0 hits everywhere except 2612.29384 in both). PDF-grep caveat: 2612.20556 PDF text contains one
`\bomp\b` match at line 830 which is a **graph-axis fragment** ("…H      S    C   E     E     E     1    5      1 … nd chem omp dit …" — pdftotext column interleaving),
with 0 matches in the HTML text; recorded as a layout artifact, not a harness mention.

**"Checked, 0 hits" (both HTML and PDF text: `oh-my-pi` = 0, `Oh My Pi` = 0, `\bomp\b`-as-harness = 0 / artifact only):**
2612.20556 (vHarness), 2612.02442 (Freehand), 2611.12300 (Reconfigurable Action Theories), 2612.13684 (AmphionLive),
2607.25890 (Distributing Security Controls), 2611.03223 (Do Agents Still Follow the Rules?…), 2610.00084 (Scientific Agents),
2611.00463 (Exo), 2610.38095 (Nemotron 3.5). No table rows exist to quote for these — there is no OMP/Pi/CC/Codex row in any of them.

### 1.1 The one mention: arXiv:2612.29384 — issue-corpus row, NOT an OMP evaluation

- **ID / title / date:** arXiv:2612.29384v1, "Self-Induced Livelock in LLM Agent Harnesses", published `2026-12-17T18:49:50Z` (arXiv API `id_list` read, HTTP 200).
- **Authors / affiliation (arXiv HTML/PDF front matter, verbatim):** "XIN XU, Carnegie Mellon University, USA / YUXIANG LIU, San Francisco State University, USA / YANG LIU, San Francisco State University, USA / JIAYU LU, Carnegie Mellon University, USA". Contact line: "Xin Xu, Carnegie Mellon University, Pittsburgh, PA, USA …; Yuxiang Liu, San Francisco State University, San Francisco, CA, USA; …".
- **Read via:** curl raw HTML `https://arxiv.org/html/2612.29384v1` (HTTP 200) and curl PDF `https://arxiv.org/pdf/2612.29384v1` → `pdftotext -layout` (HTTP 200).
- **The sole hit (PDF text line 1267; identical string in HTML text):**
  > "can1357/oh-my-pi              8   11     27     42     3      3       76"
  Table caption (verbatim): "Table 5. Screened issues from counts_by_repo.tsv. Columns i–vi count compaction, continuation, retry, repeated calls, recovery and re-injection. Classes can overlap. The final column counts each issue once per repository."
  Corpus described (verbatim): "We collected issues opened between 2025-01-01 and 2026-09-30 in the public trackers of 20 coding-agent harnesses for six classes of loops involving harness operations." and "The most-reported repositories are OpenClaw (565), Claude Code (532), Hermes (348), opencode (210), Codex (202) and Gemini CLI (165)."
- **Why this is not an OMP benchmark evaluation:** the experiments (§5, Table 3) test **six** harnesses — verbatim: "six open-source harnesses (pi, Hermes, opencode, Codex CLI, OpenClaw and the OpenHands agent SDK)" — **OMP is not among them**. OMP appears only as one of the 20 repos in the §3 issue-count corpus. Quoted Table 3 rows for the actually-tested Pi/Codex (no OMP row exists):
  > "pi 0.99.1              window 40k, 180 s                    2,731 2,733 (2,730)     0      51,982,256 livelock"
  > "Codex CLI 0.159.2      compaction limit 4,000, 180 s        1,269 1,269 (1,268)     0      29,259,621 livelock"
  Table 5 companion rows in the same issue table (verbatim): "anthropics/claude-code       85   69    126    187    17    124      532", "openai/codex                 75   30     48     93    17     10      202", "earendil-works/pi             7    0      9     13     3      1       28".
- **Sample size / versions:** issue corpus = 2,452 retained loop-related issues ("Total                       476   223   727    1110   121   263     2452"); no OMP task run exists, so no tasks×runs and no OMP version. Tested-harness versions are given for Pi/Codex above; **no OMP version is stated** (OMP was never run).
- **Competing-harness interest:** none stated for OMP — the authors build no harness in the paper (they propose a loop "governor" monitor). They study Pi/Codex/OpenClaw etc. from source; no OMP vendor conflict attaches to the issue-count row. **Do not cite the "76" as an OMP benchmark score** — it is a count of screened GitHub issues (unique issues per repo), not a pass rate.

---

## 2. Papers citing MiniMax 2612.13801 or SoL-Pi 2609.20519

### 2.0 arXiv API listing searches (curl, `export.arxiv.org/api/query`, HTTP 200 each, ≥3 s apart)

| Query | `<opensearch:totalResults>` | Entries returned |
|---|---|---|
| `all:"2612.13801"` | 0 | — (no title/abstract contains the string) |
| `all:"2609.20519"` | 0 | — |
| `all:"SoL-Pi"` | 2 | `2609.20519v1` SoL-Pi… (itself) + `2611.16627v1` "Folio: Recoverable Multi-Resolution Context Folding for Long-Horizon Language Agents" (2026-11-12) |
| `all:"MiniMax Code" AND all:harness` | 1 | `2612.13801v1` "MiniMax Code: Harness Engineering for Agent Efficiency" (itself) |

2611.16627 (Folio) was fetched full-text (`curl https://arxiv.org/html/2611.16627v1`, HTTP 200, HTML 205,193 B → stripped text 57,396 chars):
`oh-my-pi` = 0, `Oh My Pi` = 0, `\bomp\b` = 0 → **checked, 0 hits**. (It mentions SoL-Pi in title/abstract search scope but never OMP.)

### 2.1 Semantic Scholar citations — SoL-Pi 2609.20519: SUCCESS, 21 citing papers, all arXiv ones fetched

Read via `curl https://api.semanticscholar.org/graph/v1/paper/arXiv:2609.20519/citations?fields=title,externalIds,year&limit=100`
→ HTTP 200, `{"offset": 0, "data": [ … ]}`, 21 entries (`next` absent = complete list). 18 carry an `ArXiv` external id; 3 have no arXiv id
("DFAH-Bench: Benchmarking Observable Agent Instability in Financial Decision-Making"; "Completed Pairs Hide Capped Failures: A ReVerPi Case Study of Selective Context Projection"; "HarnessMM: Recursive Self-Improvement for Harness Token Efficiency" — all year 2026, **no arXiv id ⇒ no arXiv full text to fetch in this lane; recorded as listed-but-unfetched, not as checked**).

All 18 arXiv citing papers fetched full-text (`curl https://arxiv.org/html/<id>v1`, HTTP 200 except 2610.21055 — see unread note; ≥3 s apart).
Titles/dates below from arXiv API `id_list` reads (HTTP 200) + Semantic Scholar titles (agree). Grep result for each (HTML-stripped text unless noted):

- 2612.24873 (2026-12-15) Memory Enables Continual Improvement of Biomedical AI Agents — **checked, 0 hits**
- 2612.21016 (2026-12-13) El Agente Creativo: The Many Ways an Idea Begins — **checked, 0 hits**
- 2612.10354 (2026-12-07) Nanolize Code with Agents — **checked, 0 hits**
- **2612.11850 (2026-12-07) Where the Tokens Go… — HIT, see §2.2 (OMP-fork `puq code`, not stock OMP)**
- 2612.03411 (2026-12-02) USDCraft v2… — **checked, 0 hits**
- 2611.33509 (2026-11-24) Reducing T gates in product formulas with agent loops — **checked, 0 hits**
- 2611.31021 (2026-11-23) Parsing Visual Latents for Multimodal Spatial Reasoning — **checked, 0 hits**
- 2611.22299 (2026-11-17) Harnesses That Improve Themselves… — **checked, 0 hits**
- 2611.05320 (2026-11-03) PyRUA-DataFarm… — **checked, 0 hits**
- 2610.28201 (2026-10-20) MaD-RSI… — **checked, 0 hits**
- 2610.33046 (2026-10-17) Organon… — **checked, 0 hits**
- 2610.21055 (2026-10-15) Athanor… — **checked via PDF, 0 hits** (HTML HTTP 404, see §4)
- 2610.16725 (2026-10-12) Trace-to-Architecture… — **checked, 0 hits**
- 2610.14625 (2026-10-10) From Existing Methods to New Research Ideas… — **checked, 0 hits**
- 2610.02826 (2026-10-02) Scaling Trajectories for Complex Tasks… — **checked, 0 hits**
- 2609.40169 (2026-09-30) Learning from Research… — **checked, 0 hits**
- 2609.31381 (2026-09-25) Evaluating Budgeted Context Projection… — **checked, 0 hits**
- 2609.13406 (2026-09-11) Generalized Agent Iteration… — **checked, 0 hits**
Plus 2611.16627 Folio (§2.0, arXiv-API route) — **checked, 0 hits**.

### 2.2 The hit: arXiv:2612.11850 — authors' own OMP fork (`puq code`) benchmarked; stock OMP and Pi never run

- **ID / title / date:** arXiv:2612.11850v1, "Where the Tokens Go: Decision Models and Harness Optimizations in a Production Coding Agent", `arXiv:2612.11850v1 [cs.SE] 07 Dec 2026` (HTML front matter); arXiv API `published 2026-12-07T08:41:15Z`.
- **Authors / affiliation (HTML front matter, verbatim):** "Hakan Torun Affiliation: XON, Türkiye and Ali Yılmaz Affiliation: XON, Türkiye".
- **Read via:** curl raw HTML `https://arxiv.org/html/2612.11850v1` (HTTP 200, 339,207 B → stripped text 83,771 chars). Grep counts: `oh-my-pi` = 3 (1 in §1 text + 2 in the reference entry incl. URL), `Oh My Pi` = 0, `\bomp\b` = 2 (both the same "(OMP)" expansions).
- **What the hit actually is (verbatim §1):**
  > "puq code is a fork of oh-my-pi (OMP) ( Bölük and Stencil Labs, 2026 ), an open-source coding agent that builds on the Pi agent toolkit ( Zechner and Earendil Works, 2026 )."
  > "In this experience report, we document it for puq code, the terminal coding agent we develop at puq.ai ( puq.ai, 2026 ), which serves models from several providers through puq.ai's gateway."
  Reference entry (verbatim): "Oh-my-pi (OMP): a coding agent with the IDE wired in . Note: https://github.com/can1357/oh-my-pi MIT License Cited by: §1 ."
  **Stock OMP is never run as a contestant.** Every "puq code" number below is the authors' fork at various development builds. There is **no Pi row** anywhere in the comparison tables (Pi appears only as the toolkit OMP/puq build on).
- **Benchmark / sample size:** authors' own session benchmark. Verbatim: "The measurements cover 504 test-graded multi-turn benchmark sessions" and "Table 1. The 504 multi-turn sessions (3,561 turns) by purpose" (308 harness-optimizer + 92 other-agents + 104 model-router sessions, Sep 21–Nov 5 2026). Cross-agent cells: "Three sessions per cell for most comparisons" (Table 7 note `n = 3 per side`); §9.3 cells n=6/2/1 (verbatim: "samples are small: n = 6 for Codex CLI, 2 for Muse Code and 1 for Antigravity").
- **Harness versions:** **no OMP/puq-code version number is stated** (builds described only as "final state of Table 5", "development build", "from source"). One rival version is pinned (verbatim Table 10 caption): "puq code (from source) vs. OpenCode 1.19.3". Claude Code / Codex CLI versions are **unstated** in the text read.
- **Competing-harness interest — explicit (verbatim Disclosure):**
  > "Disclosure. We develop puq code, one of the compared agents, at puq.ai ( puq.ai, 2026 ), and puq.ai sells access to models, including those studied here, through its gateway. We built the agent, the benchmark and the analysis."
  → vendor self-evaluation of an OMP fork; **never cite as a stock-OMP result**.
- **Table rows quoted verbatim** (HTML-stripped text; each entry is `puq code / rival`, Δ relative to rival — there is no separate stock-OMP row to quote):
  - Table 7 caption: "Table 7. Cost and tokens per session, puq code vs. Claude Code, both at high from clean profiles ( n = 3 per side; mean per session; cost at the prices of Table 2 ; Δ relative to Claude Code; …). Each entry gives puq code / Claude Code."
    > "Sonnet, 4 turns 0.174 / 0.215 − 19 % [ − 38 , + 5 ] 265k / 356k ( − 26 % ) 17.0k / 21.7k ( − 21 % ) 7.8k / 9.0k ( − 13 % )"
    > "Opus, 4 turns 0.479 / 0.487 − 2 % [ − 15 , + 14 ] 431k / 417k ( + 4 % ) 29.9k / 29.9k ( 0 % ) 12.2k / 12.7k ( − 4 % )"
    > "Sonnet, 12 turns 1.59 / 1.80 − 11 % [ − 31 , + 13 ] 4.10M / 4.46M ( − 8 % ) 122k / 127k ( − 3 % ) 46.5k / 58.8k ( − 21 % )"
    > "Opus, 12 turns 3.28 / 3.58 − 8 % [ − 27 , + 15 ] 6.75M / 6.95M ( − 3 % ) 156k / 151k ( + 3 % ) 57.5k / 71.7k ( − 20 % )"
    And: "No cost difference in Table 7 is resolved: every 95% interval spans zero." Quality: "The same tests passed on both sides" — cost tokens only, no pass-rate separation (verbatim §11: "every session in the tables passed every test, so the benchmark does not separate the agents on quality").
  - Table 9 caption: "Table 9. Cost and tokens per session in the four-turn scenario, a development build of puq code vs. each vendor's own CLI on the same model (effort medium on both sides; mean per session; …). Each entry gives puq code / vendor CLI."
    > "Claude Opus 5.5 Claude Code 6 / 6 0.331 / 0.381 ( − 13 % ) < 0.1k / < 0.1k 279k / 311k ( − 10 % ) 7.9k / 9.5k ( − 17 % ) 13.8 / 12.3"
    > "GPT-6 Sol Codex CLI 6 / 6 0.339 / 0.468 ( − 28 % ) 55.0k / 60.4k ( − 9 % ) 763k / 1,299k ( − 41 % ) 7.7k / 8.7k ( − 11 % ) 31.5 / 40.3"
  - Table 10 (OpenCode, for completeness): "MiMo-V2.6-Pro 0.0358 / 0.0304 ( + 18 % ) … 21.0 / 27.0" / "DeepSeek V4 Pro 0.0423 / 0.0316 ( + 34 % ) … 21.7 / 24.7" — puq code **cost more** than OpenCode 1.19.3 here (both unresolved).
  - Router headline (Table 6, verbatim cells): "Real world, 6 turns Claude Code, Opus 5.5 4/4 28.0 30.8k 1.15M 1.10 puq code, Opus 5.5 4/4 32.8 28.6k 1.20M 1.09 − 1 % [ − 22 , + 23 ] puq code, routed (all Sonnet 5.5) 4/4 25.0 16.5k 0.64M 0.38 − 65 % [ − 71 , − 59 ]" — the "−65%" is a *model-routing* effect (Sonnet vs Opus), not a harness effect; the paper says so itself.
- **Relation to SoL-Pi (why Semantic Scholar lists it as citing 2609.20519):** §12 discussion, verbatim: "SoL-Pi searches harness designs automatically and reports 44.7–49.0% less token traffic and about one third lower API cost at performance comparable to Pi, with estimated hourly savings against native Codex and Claude Code harnesses ( Liu et al., 2026 ). It extends Pi ( Zechner and Earendil Works, 2026 ) …" — a literature citation, not an OMP evaluation.

### 2.3 Semantic Scholar citations — MiniMax 2612.13801: UNREAD (429 on every try)

`curl https://api.semanticscholar.org/graph/v1/paper/arXiv:2612.13801/citations?fields=title,externalIds,year&limit=100`
tried 4 times this lane (60 s waits between tries per brief): HTTP **429** every time, body verbatim:
`{"message": "Too Many Requests. Please wait and try again or apply for a key for higher rate limits. https://www.semanticscholar.org/product/api#api-key-form", "code": "429"}`.
(The SoL-Pi endpoint succeeded on its first try in between, so the failure is endpoint/rate-specific, not a network outage.)
**Consequence:** papers citing MiniMax 2612.13801 are **unknown in this lane** — not "none". The arXiv-API string searches (§2.0) found no additional citer by title/abstract, and captures (§0) list none.

---

## 3. Consolidated checked lists

**New OMP-mentioning papers found by this lane (2, neither evaluates stock OMP):**
- arXiv:2612.29384 — 1 mention (`can1357/oh-my-pi`, issue-corpus Table 5); OMP not experimentally tested. §1.1.
- arXiv:2612.11850 — OMP named as the base of the authors' fork `puq code`, which *is* benchmarked (vs Claude Code/Codex CLI/OpenCode, no Pi row). §2.2.

**Checked, 0 hits (full text read; `oh-my-pi`/`Oh My Pi`/`omp`-as-harness all absent):**
Broad-query remainder (9): 2612.20556, 2612.02442, 2611.12300, 2612.13684, 2607.25890, 2611.03223, 2610.00084, 2611.00463, 2610.38095.
SoL-Pi citers fetched (18): 2612.24873, 2612.21016, 2612.10354, 2612.03411, 2611.33509, 2611.31021, 2611.22299, 2611.05320,
2610.28201, 2610.33046, 2610.21055 (PDF), 2610.16725, 2610.14625, 2610.02826, 2609.40169, 2609.31381, 2609.13406 (+ 2611.16627 Folio via arXiv route; 2612.11850 is the hit above).
(Counts: 17 zero-hit citers + 2612.11850 hit = 18 arXiv citers; Folio is additional.)

**Listed but NOT fetched (no arXiv full text available to this lane):**
3 Semantic Scholar citers of 2609.20519 without arXiv ids (§2.1); all papers citing 2612.13801 (§2.3, endpoint unread).

## 4. Unreadable / incomplete — exact errors (consolidated)

- **Semantic Scholar citations for arXiv:2612.13801** (`api.semanticscholar.org/graph/v1/paper/arXiv:2612.13801/citations`) — HTTP **429** on 4 attempts (60 s waits), body: `{"message": "Too Many Requests. Please wait and try again or apply for a key for higher rate limits. https://www.semanticscholar.org/product/api#api-key-form", "code": "429"}`. Citing set for the MiniMax paper therefore **unobtained**.
- **arXiv HTML for 2610.21055** (`https://arxiv.org/html/2610.21055v1`) — HTTP **404** (6,399 B stub). Recovered via `https://arxiv.org/pdf/2610.21055v1` (HTTP 200) + `pdftotext` → checked, 0 hits. Not counted as unread.
- No other fetch failed: all 10 broad-remainder papers (HTML+PDF) and 17/18 citers (HTML) returned HTTP 200; requests spaced ≥3 s (arXiv) / ≥60 s retries (Semantic Scholar).

## Bottom line

- **New OMP-evaluating papers found: none.** Re-running L7's 19-result query and fetching the 10-paper backlog (9× "checked, 0 hits" + 2612.29384's single issue-corpus mention), plus fetching all 18 arXiv-id Semantic Scholar citers of SoL-Pi 2609.20519 (17× "checked, 0 hits" + 2612.11850's fork evaluation), produced **no paper that runs stock Oh My Pi next to Pi, Claude Code, or Codex**.
- The only two stock-OMP evaluations on arXiv remain the previously recorded ones: **MiniMax 2612.13801** (Table 15; full-text only, API `all:"oh-my-pi"` = 0 reconfirmed by §2.0-style searches) and **SoL-Pi 2609.20519** (Table 1; discovery2 §B1).
- Open gap for a future lane: Semantic Scholar's citing list for 2612.13801 (429-blocked here) — papers citing MiniMax that evaluate OMP cannot be ruled out until that endpoint returns.
- Carry-forward warnings: (i) 2612.11850's numbers are `puq code` (an OMP fork), vendor-measured — label "OMP fork, authors' own benchmark", never "OMP score"; (ii) 2612.29384's OMP "76" is an issue count, not a score.
