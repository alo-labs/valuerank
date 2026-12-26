# L5 verification — raw-source check of draft claims

- Lane: L5. Output: `verify.md`.
- Checked: 2026-12-22 (curl `Date` headers `Tue, 22 Dec 2026 14:06 GMT` and following).
- How read: `curl -sL` raw HTML with a browser user-agent, redirects followed; response headers and bodies saved under `work/l5/` (`*.headers`, `*.html`); text extracted with a local strip script (`work/l5/strip.py`, scripts/styles removed, table cells kept). Where a site offered a markdown alternate (Composio) it was fetched too and agreed. The Artificial Analysis index page carries its data in escaped JSON inside the HTML (`\"`); quoted fragments below are shown decoded from `\"` to `"`.
- `ADVISOR.md` appeared during the run and was read and applied where it concerned this lane (notably: Korean page = secondary to the Composio Kimi K3 primary; Vals/Arena expected "Pi, no OMP"; Stencil = edit-format/vendor source; AA metric/unit/column order must be named).
- `captures/` was checked before finishing. It contained `captures/harness-leaderboard.txt` (built-in browser capture of the HF Harness Leaderboard) and `captures/fh-api-summary.json` (FrontierHarness). Neither contains any of the seven L5 pages below, so no L5 number in this file is sourced from a capture; they are recorded here only to show the check was done.
- Verdict key: **CONFIRMED** = exact value seen in the raw page; **DIFFERENT** = page value differs (given); **NOT FOUND** = not present on the fetched page. Derived arithmetic is labelled "derived", never presented as a printed page value.
- Identity scope: Pi = Mario Zechner's coding agent (earendil-works/pi); OMP = Oh My Pi (can1357/oh-my-pi). No other "Pi"/"OMP" was counted.

## Summary table

| # | Page (short) | Page date | All claimed numbers? | OMP row? |
|---|---|---|---|---|
| 1 | composio.dev/blog/pi-vs-omp | 2026-09-01 | Yes — all CONFIRMED | Yes |
| 2 | digitalmarketer.co.kr Korean tier-list page | 2026-09-23 (mod. 2026-11-27) | Yes — all CONFIRMED (secondary source) | Yes |
| 3 | stencil.so/blog/the-harness-problem | 2026-02-12 | Yes — all CONFIRMED | No agent row; edit-format test |
| 4 | vals.ai/benchmarks/harness-benchmark | 2026-12-09 (regraded 2026-12-17) | Yes — all CONFIRMED | No — Pi, no OMP |
| 5 | artificialanalysis.ai comparisons (×2 URLs) | URLs return 404, no page date; live index payload materialised 2026-12-22 | NOT FOUND on the named URLs (404, no Wayback snapshot); values consistent with live index component rewards (derived) | No on live index; unverifiable on 404 URLs |
| 6 | arena.ai/blog/coding-agents-harness-tax | Published 2026-09-16, updated 2026-09-18 | Yes — CONFIRMED | No — Pi, no OMP |
| 7 | productcompass.pm/p/deepseek-harness-vs-claude-code | 2026-11-05 (page: last updated 2026-11-29; bench 2026-10-17–20) | Yes — CONFIRMED | No |

---

## 1. composio.dev/blog/pi-vs-omp — Pi 20/30, OMP 17/30, Claude Code 16/30, Codex 16/30; median 132.2 s vs 272.4 s; $0.028 vs $0.103 per success

- **URL as claimed:** `https://composio.dev/blog/pi-vs-omp`
- **How read:** curl raw HTML; HTTP 308 redirect to `https://composio.dev/content/pi-vs-omp`, then HTTP 200 (362,284 bytes). Markdown alternate `https://composio.dev/content/pi-vs-omp.md` also fetched (HTTP 200) and carries the same numbers.
- **Page date:** `by Shrijal Sep 1, 2026 12 min read Harness AI Agents`; embedded JSON `"datePublished":"2026-09-01T00:00:00.000Z"`, `"dateModified":"2026-09-01T00:00:00.000Z"`.
- **Setup on page:** `We ran 30 hard agentic tool use tasks against real apps through our hosted MCP router. Eight harnesses, all using the same model, DeepSeek V4 Flash , with a 900-second limit per task.`
- **OMP row:** **Yes** — OMP is a main column/row throughout (TL;DR table, results table, scorecard).

### Verdicts

| Claim | Verdict | Page value |
|---|---|---|
| Pi 20/30 | **CONFIRMED** | 20/30 |
| OMP 17/30 | **CONFIRMED** | 17/30 |
| Claude Code 16/30 | **CONFIRMED** | 16 (of the same 30-task set) |
| Codex 16/30 | **CONFIRMED** | 16 (of the same 30-task set) |
| Median 132.2 s (Pi) vs 272.4 s (OMP) | **CONFIRMED** | Pi 132.2s, OMP 272.4s |
| $0.028 (Pi) vs $0.103 (OMP) per success | **CONFIRMED** | Pi $0.028, OMP $0.103 |

### Exact supporting lines (raw page text)

TL;DR table:

> `| 20/30 tasks passed`
> `| 17/30 tasks passed`
> `| $0.028`
> `| $0.103`
> `| 132.2s median per task`
> `| 272.4s median, slowest of all eight harnesses`

Results table (`Harness (DeepSeek V4 Flash, hard 30 set) | Tasks passed | Median time | Avg tokens per task | Total cost | Cost per success`):

> `Pi` / `| 20/30 (66.7%)` / `| 132.2s` / `| 558,885` / `| $0.56` / `| $0.028`
> `OMP` / `| 17/30 (56.7%)` / `| 272.4s` / `| 742,283` / `| $1.75` / `| $0.103`

Claude Code / Codex counts (prose, same 30-task run):

> `17/30 made it the second-best harness among the eight . It beat Claude Code at 16, Codex at 16, DeepAgents at 16, Hermes at 15, and OpenCode at 14 on the exact same model.`

Caveat printed on the page (must travel with the costs):

> `⚠️ NOTE : Pi ran on high reasoning instead of max, and 24 of its 30 trials went through the official DeepSeek API instead of OpenRouter. The cost numbers especially should be read with those two catches in mind.`

---

## 2. digitalmarketer.co.kr/insights/oh-my-pi-omp-coding-agent-tier-list — OMP 22/25, Claude Code 19/25, Pi 18/25, Codex 17/25

- **URL as claimed:** `https://digitalmarketer.co.kr/insights/oh-my-pi-omp-coding-agent-tier-list`
- **How read:** curl raw HTML; HTTP 308 redirect to `https://www.digitalmarketer.co.kr/insights/oh-my-pi-omp-coding-agent-tier-list`, then HTTP 200 (279,843 bytes).
- **Page date:** `홍승협(준이아빠) 게시 2026.09.23 수정 2026.11.27`; embedded JSON `"datePublished":"2026-09-23T00:00:00.000Z"`, `"dateModified":"2026-11-27T12:20:00.000Z"`.
- **OMP row:** **Yes** — `Oh My Pi` rows throughout the comparisons and in the 25-task table below.
- **Source status:** **secondary**. The page itself attributes the 25-task experiment to an unnamed MCP/tools vendor ("한 MCP 도구 회사의 것" in the raw text rendering: `omp가 1위로 나온 공개 실험은 한 MCP 도구 회사의 것입니다.`) and presents it as the August half of a two-experiment reversal. The primary was fetched independently (see "Primary confirmation" below) and matches exactly, so this counts as **one** benchmark with Composio, not an independent second test.

### Verdicts

| Claim | Verdict | Page value |
|---|---|---|
| OMP 22/25 | **CONFIRMED** | Oh My Pi 22/25 (88%) |
| Claude Code 19/25 | **CONFIRMED** | Claude Code 19/25 (76%) |
| Pi 18/25 | **CONFIRMED** | Pi 18/25 (72%) |
| Codex 17/25 | **CONFIRMED** | Codex 17/25 (68%) |

### Exact supporting lines (Korean, raw page text)

Context line:

> `이 회사는 2026년 8월 초 Kimi K3 한 모델을 하네스 8개에 연결해, 슬랙과 스프레드시트, 청구서 같은 실제 앱을 MCP로 다루는 과제 25개를 돌렸습니다. 성공률은 omp가 1위였지만 성공당 비용은 Hermes가 더 낮았습니다.`

Table (`8월 실험 통과율(Kimi K3, 과제 25개)`):

> `Oh My Pi 22/25 (88%) 성공당 0.52달러`
> `Claude Code 19/25 (76%) 성공당 1.96달러`
> `Pi 18/25 (72%) 성공당 0.57달러`
> `Codex 17/25 (68%) 성공당 0.66달러`

Raw HTML carries the same cells, e.g. `<strong>Oh My Pi</strong><span class="cv-bar-val">22/25 (88%)</span>` and `aria-label="Claude Code 19/25 (76%)"`.

The page also prints the reversal against the September Composio test (good conflict record, see §8):

> `Oh My Pi | 22개 통과 성공당 0.52달러 | 17개 통과 성공당 0.103달러`
> `Pi | 18개 통과 성공당 0.57달러 | 20개 통과 성공당 0.028달러`

### Primary confirmation (fetched this run, curl raw HTML)

`https://composio.dev/content/best-ai-agent-harnesses` — HTTP 200 (407,521 bytes); `by Sunil Kumar Dash Aug 4, 2026`; `"datePublished":"2026-08-04T00:00:00.000Z"`. Setup line: `we ran the same Kimi K3 model through eight agent harnesses and gave each one the same 25 tasks.` Table rows:

> `Oh My Pi` / `| 22/25` / `| 88%` / `| 231.7s` / `| 248` / `| $0.52`
> `Claude Code` / `| 19/25` / `| 76%` / `| 330.5s` / `| 293` / `| $1.96`
> `Pi Agent` / `| 18/25` / `| 72%` / `| 156.2s` / `| 223` / `| $0.57`
> `Codex` / `| 17/25` / `| 68%` / `| 233.4s` / `| 297` / `| $0.66`

All four claimed counts match the primary as well as the Korean secondary.

---

## 3. stencil.so/blog/the-harness-problem — 16 models, 180 tasks, 3 runs; hashline beats patch in 14 of 16; Grok Code Fast 1 6.7% to 68.3%

- **URL as claimed:** `https://stencil.so/blog/the-harness-problem`
- **How read:** curl raw HTML; HTTP 200 (65,251 bytes), no redirect.
- **Page date:** `Can Bölük 2026-02-12`; embedded JSON `"datePublished":"2026-02-12"`.
- **OMP row:** **No agent-vs-agent OMP row.** This is an edit-format test (patch vs replace vs hashline across models), written by OMP's maker (vendor source; footer `© 2026 Stencil Labs, Inc.`). OMP appears only as the project link: `All code, benchmarks, and per-run reports: omp`.

### Verdicts

| Claim | Verdict | Page value |
|---|---|---|
| 16 models | **CONFIRMED** | 16 models |
| 180 tasks | **CONFIRMED** | 180 tasks |
| 3 runs | **CONFIRMED** | 3 runs |
| hashline beats patch in 14 of 16 | **CONFIRMED** | 14/16 |
| Grok Code Fast 1 6.7% → 68.3% | **CONFIRMED** | 6.7% to 68.3% |

### Exact supporting lines (raw page text)

> `+15pts avg over patch, 16 models`
> `Pass rate per model per edit format · 3 runs × 180 tasks, fresh session each ·`
> `hashline beats patch in 14/16 models; the v2 revision improves further in 12/16 —`
> `3 runs per task, 180 tasks per run. Fresh agent session each time, four tools (read, edit, write).`
> `Sixteen models, three edit tools, and the outcome is unambiguous: patch is the worst format for nearly every model, hashline matches or beats replace for most, and the weakest models gain the most. Grok Code Fast 1 went from 6.7% to 68.3%, a tenfold improvement, because patch was failing so catastrophically that the model's actual coding ability was almost completely hidden behind mechanical edit failures.`

Chart titles in the raw HTML give the three formats for that model — `title="patch 6.7%"`, `title="replace 66.7%"`, `title="hashline 68.3%"` — i.e. 6.7%→68.3% is **against patch**; against plain string-replace the gain is 66.7%→68.3% (1.6 points) on this same page's chart. Record both; do not quote 6.7→68.3 without naming patch as the baseline.

---

## 4. vals.ai/benchmarks/harness-benchmark — Opus 5.5 Pi 63.60, Claude Code 58.63; GPT-6.2 Sol Codex 59.28, Pi 58.29

- **URL as claimed:** `https://vals.ai/benchmarks/harness-benchmark`
- **How read:** curl raw HTML; HTTP 308 redirect to `https://www.vals.ai/benchmarks/harness-benchmark`, then HTTP 200 (184,208 bytes). Scores appear both in the rendered leaderboard tables and in embedded chart JSON in the same HTML.
- **Page date:** `Updated 12/9/2026`; chart heading `Harness Benchmark • Dec 09, 2026`; embedded `"date": "2026-12-09"`. Footnote on page: `This benchmark was updated on 12/17/26 to grade every Vibe Code Bench application with the Vibe Code Bench v1.1.1 grader... Vibe Code Bench scores are lower for every model and harness, and overall scores dropped by 1 to 3 percentage points.` The leaderboard values below are the current (post-regrade) page values.
- **OMP row:** **No — Pi, no OMP.** Absence checked in stripped text and raw HTML: 0 occurrences of `OMP` / `Oh My Pi`. Harness set is stated on the page: `Each runs in its lab’s own harness (Claude Code, Codex and Antigravity) and in two third-party harnesses, Pi and OpenCode.` Version table: `Claude Code | 2.1.332`, `Codex | 0.163.0`, `Antigravity | 1.4.2`, `Pi | 1.5.0`, `OpenCode | 1.18.29`.

### Verdicts (units: overall score %; models at Medium effort)

| Claim | Verdict | Page value |
|---|---|---|
| Claude Opus 5.5 — Pi 63.60 | **CONFIRMED** | 63.60% |
| Claude Opus 5.5 — Claude Code 58.63 | **CONFIRMED** | 58.63% |
| GPT-6.2 Sol — Codex 59.28 | **CONFIRMED** | 59.28% |
| GPT-6.2 Sol — Pi 58.29 | **CONFIRMED** | 58.29% |

### Exact supporting lines (raw page text)

> `Claude Opus 5.5 (Medium) leaderboard Rank | Model | Harness | Score | Cost / Test | Duration / Test |`
> `1 | Claude Opus 5.5 (Medium) | Pi | 63.60% | $19.95 | 1h03m |`
> `3 | Claude Opus 5.5 (Medium) | Claude Code | 58.63% | $26.29 | 50m34s |`
> `GPT-6.2 Sol (Medium) leaderboard Rank | Model | Harness | Score | Cost / Test | Duration / Test |`
> `2 | GPT-6.2 Sol (Medium) | Codex | 59.28% | $1.61 | 17m51s |`
> `3 | GPT-6.2 Sol (Medium) | Pi | 58.29% | $1.33 | 17m37s |`

Embedded JSON agrees (e.g. `"harness":"Pi","score":63.603` for `anthropic/claude-opus-5-5-medium-pi`; `"harness":"Claude Code","score":58.628`; `"modelLabel":"GPT-6.2 Sol (Medium)","harness":"Codex","score":59.279`; `"harness":"Pi","score":58.292`).

Page's own uncertainty line: `For each model, the overall scores in its three harnesses fall within 6 percentage points of each other, around the size of the error bars.`

---

## 5. artificialanalysis.ai/agents/coding-agents/comparisons/claude-code-vs-pi and /codex-vs-pi — GLM-5.3-Flash 39/30/28 and GPT-6 Luna 22/21/26 (Claude Code/Pi/Codex)

### 5a. The two named URLs: unreadable — exact error

- **URLs as claimed:**
  - `https://artificialanalysis.ai/agents/coding-agents/comparisons/claude-code-vs-pi`
  - `https://artificialanalysis.ai/agents/coding-agents/comparisons/codex-vs-pi`
- **How read:** curl raw HTML, redirects followed.
- **Result for both:** **HTTP 404**, final URL unchanged, body is the site's `__next_error__` shell (`<title>Artificial Analysis</title>`, 88,566 / 88,640 bytes). Neither 404 body contains the claimed GLM/Luna numbers (the only "GPT-6 Luna" string in either body is an unrelated changelog sentence: `Five agentic GPT-6 Luna (medium) judge sessions grade each attempt instead of one GPT-5.6 Luna (medium) call per criterion.`).
- **Other raw routes tried:**
  - Reversed slugs `pi-vs-claude-code` and `pi-vs-codex`: also HTTP 404 (88,566 / 88,554 bytes).
  - Prefixed `https://artificialanalysis.ai/en/agents/coding-agents/comparisons/claude-code-vs-pi`: HTTP 404 (redirects to the same unprefixed URL).
  - API probe `https://artificialanalysis.ai/api/agents/coding-agents/comparisons/claude-code-vs-pi`: HTTP 404.
  - Wayback availability API (`https://archive.org/wayback/available?url=...` and with `timestamp=20261222`): HTTP 200 with `{"archived_snapshots": {}}` for **both** URLs — no snapshot exists.
  - Wayback CDX (`https://web.archive.org/cdx/search/cdx?url=artificialanalysis.ai/agents/coding-agents/comparisons/*&output=text&limit=100&collapse=urlkey`): lists 28 archived comparison slugs (e.g. `claude-code-vs-codex` 20260719180954, `claude-code-vs-opencode`, `codex-vs-opencode`); **neither `claude-code-vs-pi` nor `codex-vs-pi` appears**.
  - Direct Wayback `https://web.archive.org/web/2026/https://artificialanalysis.ai/agents/coding-agents/comparisons/claude-code-vs-pi` (and the codex twin): HTTP 404.
  - Valid neighbours do load, so this is slug-specific, not a site outage: `https://artificialanalysis.ai/agents/coding-agents/comparisons` HTTP 200; `https://artificialanalysis.ai/agents/coding-agents` HTTP 200.

**Verdict for the named comparison pages: NOT FOUND (HTTP 404, no Wayback snapshot). No page date exists to record.**

### 5b. Cross-check on the live Artificial Analysis coding-agents index (other raw route)

The same underlying evaluations are published on `https://artificialanalysis.ai/agents/coding-agents` (curl raw HTML, HTTP 200, 1,273,425 bytes). Its embedded JSON payload (materialisation stamps `2026-12-22T09:18:09...` in the eval objects) lists per-harness rows for both models at **Max** effort. The page defines the metric:

> `The Artificial Analysis Coding Agent Index is a composite score built from FrontierCode-AA 2.0, Terminal-Bench 4.1, and SWE-Atlas-QnA-AA .`
> `The index is computed from FrontierCode-AA 2.0, Terminal-Bench 4.1, and SWE-Atlas-QnA-AA. For the current Artificial Analysis Coding Agent Index, the public methodology is a simple average across those benchmark scores.`
> `Coding Agent Index by Harness: GPT-6 Luna (Max)` / `Artificial Analysis Coding Agent Index v2.1 incorporates 3 benchmarks: FrontierCode-AA 2.0, Terminal-Bench 4.1, and SWE-Atlas-QnA-AA · Higher is better`

So the unit behind 39/30/28 and 22/21/26 is **Coding Agent Index points (0–100 scale; simple mean of the three 0–1 eval rewards × 100), Max effort**, column order **Claude Code / Pi / Codex** as claimed. The index chart values are rendered client-side; what the raw HTML prints are the three component rewards per row. Averaging those printed rewards (derived arithmetic, shown in full so it can be re-checked) rounds to exactly the claimed integers:

GLM-5.3-Flash (Max) — component rewards printed in raw JSON (`"displayLabel":"Claude Code - GLM-5.3-Flash (Max)"` etc.):

> Claude Code: frontiercode-v2.0 `0.187724747474747`, swe-atlas-qna `0.556451612903226`, terminal-bench-v4 `0.424242424242424` → mean 38.947… → **39**
> Pi: frontiercode-v2.0 `0.154502777777778`, swe-atlas-qna `0.473118279569893`, terminal-bench-v4 `0.267676767676768` → mean 29.843… → **30**
> Codex: frontiercode-v2.0 `0.151243686868687`, swe-atlas-qna `0.46505376344086`, terminal-bench-v4 `0.217171717171717` → mean 27.782… → **28**

GPT-6 Luna (Max):

> Claude Code: frontiercode-v2.0 `0.221381818181818`, swe-atlas-qna `0.344086021505376`, terminal-bench-v4 `0.101010101010101` → mean 22.216… → **22**
> Pi: frontiercode-v2.0 `0.192450252525252`, swe-atlas-qna `0.362903225806452`, terminal-bench-v4 `0.0808080808080808` → mean 21.205… → **21**
> Codex: frontiercode-v2.0 `0.240889898989899`, swe-atlas-qna `0.384408602150538`, terminal-bench-v4 `0.151515151515152` → mean 25.894… → **26**

### Verdicts

| Claim (Claude Code / Pi / Codex) | Named comparison URL | Live index cross-check |
|---|---|---|
| GLM-5.3-Flash 39 / 30 / 28 | **NOT FOUND** (HTTP 404; no snapshot) | Component rewards printed; simple-average rounds to 39 / 30 / 28 — consistent (derived) |
| GPT-6 Luna 22 / 21 / 26 | **NOT FOUND** (HTTP 404; no snapshot) | Component rewards printed; simple-average rounds to 22 / 21 / 26 — consistent (derived) |

- **OMP row:** **No** on the live index (0 occurrences of `oh-my-pi` / `Oh My Pi` in the raw HTML; harness list includes Pi, Claude Code, Codex, OpenCode, etc.). On the two 404 URLs an OMP row cannot be assessed either way.
- Do **not** cite the comparison URLs as read. If the draft keeps 39/30/28 and 22/21/26, cite the coding-agents index page, name the metric as Coding Agent Index (Max), and note the comparison slugs 404 with no archived snapshot as of 2026-12-22.

---

## 6. arena.ai/blog/coding-agents-harness-tax — Fable 5 $0.67 (Pi) vs $1.33 (Claude Code)

- **URL as claimed:** `https://arena.ai/blog/coding-agents-harness-tax`
- **How read:** curl raw HTML; HTTP 200 (1,929,068 bytes), no redirect. The sentence below appears in the body text and three times in embedded JSON in the same HTML.
- **Page date:** `Published on 16 Sept 2026` / `Last updated on 18 Sept 2026`. Title on page: `HarnessTax: How Much Does the Harness Matter for Coding Agents?`
- **Setup on page:** `We evaluate 21 model–harness pairs spanning seven models and three harnesses—Claude Code, Codex CLI, and Pi—on SWE-bench Lite and Terminal-Bench 2.0` and `We compare 21 model–harness pairs on the same 30 randomly sampled tasks from each benchmark... We run each pair three times per task` (high effort; prices from `a fixed direct-API price list dated September 1, 2026`).
- **OMP row:** **No — Pi, no OMP.** 0 occurrences of `OMP` / `Oh My Pi` in stripped text; the harness set is explicitly the three above.

### Verdict

| Claim | Verdict | Page value |
|---|---|---|
| Fable 5 cost $0.67 in Pi vs $1.33 in Claude Code | **CONFIRMED** | Pi $0.67, Claude Code $1.33 (per attempt, SWE-bench Lite) |

### Exact supporting line (raw page text)

> `Claude Fable 5 solves 97.8% of attempts in Claude Code, 96.7% in Codex and 96.7% in Pi, yet Claude Code costs about twice as much as Pi ($1.33 vs $0.67).`

Note the parenthetical order on the page is (Claude Code vs Pi); the assignment $1.33→Claude Code, $0.67→Pi is the same as claimed. Supporting lines: `Across shared models, Claude Code costs about 2.0× as much as Pi and 1.6× as much as Codex on SWE-bench Lite` and `For Fable 5 on SWE-bench Lite, Pi and Claude Code average 15.4 and 15.3 turns per attempt, yet Claude Code costs about twice as much for a 1.1% increase in the success rate.`

---

## 7. productcompass.pm/p/deepseek-harness-vs-claude-code — max effort Pi 42.2, Claude Code 39.1

- **URL as claimed:** `https://productcompass.pm/p/deepseek-harness-vs-claude-code`
- **How read:** curl raw HTML; redirects (www, then https) to `https://www.productcompass.pm/p/deepseek-harness-vs-claude-code`, HTTP 200 (164,505 bytes).
- **Page date:** embedded `"datePublished":"2026-11-05T19:21:34+00:00"`; page line `Last updated: November 29, 2026.` Bench itself: `DeepSeek V4.1 Flash 1017 on Bug Hunt Bench in nine harnesses, October 17-20, 2026.`
- **OMP row:** **No.** 0 occurrences of `OMP` / `Oh My Pi` in stripped text. The nine harnesses are listed on the page (max/high/low rows quote DeepSeek Harness, Pi, Claude Code, OpenCode, Grok Build CLI, Codex CLI, Hermes Agent, Kilo Code); OMP is not among them.

### Verdicts (unit: mean planted bugs fixed of 105 per run)

| Claim | Verdict | Page value |
|---|---|---|
| Max effort Pi 42.2 | **CONFIRMED** | 42.2 ($0.83/run) |
| Max effort Claude Code 39.1 | **CONFIRMED** | 39.1 ($1.01/run) |

### Exact supporting lines (raw page text)

> `Max effort: DeepSeek Harness 42.7 ($1.84), Pi 42.2 ($0.83), Claude Code 39.1 ($1.01), OpenCode 37.6 ($0.96).`
> `Pi, a small open-source harness, scored 42.2 for $0.83.`
> `Mean planted bugs fixed of 105, with the cost per run:`

Run counts on page: `Seven runs each for DeepSeek Harness and Claude Code at max, five for every other row. That's 89 runs in all.` — i.e. Pi's 42.2 is a mean of five runs, Claude Code's 39.1 a mean of seven.

---

## 8. Conflicts and caveats recorded (not smoothed over)

1. **Composio ran two opposite tests.** Kimi K3, 25 tasks (2026-08-04 primary): OMP 22/25 first, Pi 18/25. DeepSeek V4 Flash, 30 tasks (2026-09-01): Pi 20/30 first, OMP 17/30. Different model, task set and n; the Korean secondary page prints both side by side. Report together; neither cancels the other.
2. **Korean page is not independent evidence** for 22/19/18/17 — it re-reports the Composio Kimi K3 test (verified against the Composio primary above, identical table). Count once.
3. **Stencil 6.7%→68.3% baseline:** vs patch. On the same page's chart, string-replace already scores 66.7% for Grok Code Fast 1 (`title="replace 66.7%"`), so hashline-vs-replace is +1.6 points. The page is also a vendor (OMP maker's) edit-format test, not an agent comparison.
4. **Vals scores are post-regrade.** Header date 12/9/2026, but the page notes a 12/17/26 regrade that dropped overall scores by 1–3 points. The confirmed 63.60/58.63/59.28/58.29 are the current page values.
5. **AA comparison URLs are dead (404, never archived)** while the numbers they allegedly carried are consistent with the live index page's component rewards under the page's own simple-average definition. URL-level claim = NOT FOUND; number-level = derived-consistent. Cite the index page, not the dead slugs.
6. **Arena parenthetical order** is `($1.33 vs $0.67)` for (Claude Code vs Pi) — same assignment as the claim, reversed presentation order.
7. **Composio DeepSeek costs carry the page's own warning** (Pi on high not max; 24/30 trials via official DeepSeek API). Quote the NOTE whenever $0.028/$0.103 are used.
8. **Small-n caution (page-stated setups):** Composio tests are single runs of 25/30 tasks; Product Compass Pi max-effort mean is 5 runs. Gaps of 1–3 tasks there are within run-to-run noise on the pages' own terms (Product Compass: `that gap is inside run-to-run noise` for its headline comparison).

## 9. OMP-row presence at a glance

| Page | OMP row? | Basis |
|---|---|---|
| composio pi-vs-omp | Yes | OMP column/rows in TL;DR + results tables |
| digitalmarketer (Korean) | Yes | `Oh My Pi 22/25` table + comparison rows throughout |
| stencil.so harness-problem | No (mention only) | Edit-format chart; only `All code...: omp` link line |
| vals.ai harness-benchmark | No | 0 hits; harness list = lab harness / OpenCode / Pi |
| artificialanalysis.ai | No (index); unknown (404 URLs) | 0 hits for oh-my-pi in live index HTML |
| arena.ai harness-tax | No | 0 hits; 7 models × Claude Code/Codex CLI/Pi only |
| productcompass.pm | No | 0 hits; nine-harness lists contain no OMP |

