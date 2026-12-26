# ADVISOR: review of the L1–L5 brief
Checked 2026-12-22 with curl and gh. **[seen]** = I read it in the raw source. **[unchecked]** = a suggestion to test. Lanes must still quote their own source lines.

## 1. Findings that change the plan
1. **The HF board has moved and has JSON [seen].** It is now `harness-hub/harness-leaderboard`; the old `joelniklaus-…hf.space` host returns 404. No need to dig through LAB_NOTEBOOK.md for scores:
   - `https://harness-hub-harness-leaderboard.hf.space/api/index` (200, 1.2 MB)
   - `https://huggingface.co/buckets/harness-hub/harness-leaderboard/resolve/results/cells.csv` (200; one row per harness × model × effort × benchmark, with CI, trials, cost, rank)
   - same base: `results/README.md` (schema), `index/public.json`; past boards are under `releases/`
2. **The FrontierHarness conflict is settled [seen].** The full table is in the v1.1 README:
   `gh api "repos/frontier-harness-eval/eval/contents/README.md?ref=release/v1.1" -H "Accept: application/vnd.github.raw"`
   - `| Pi | $0.976 | 57.7% | 94.5% | 54m 01s | `1.4.0` |`
   - `| Oh My Pi | $0.983 | 57.3% | 93.1% | 59m 13s | `18.12.6` |`
   - `| Claude Code | $1.55 | 58.9% | …`, `| **Codex CLI** | **$0.937** | 61.1% | …`, `| ZCode | $1.06 | **61.9%** | …`
   - The post says "four harnesses are on the line: OpenCode v2 (lowest cost per task, $0.561), Pi, Codex CLI and ZCode (highest pass rate, 61.9%)". The 61.9% belongs to ZCode only, so mer.vin was right and the grouping was a misreading.
3. **v1.0 does include OMP [seen].** README at `ref=release/v1.0`, and runta.com/blog/introducing-frontierharness-eval/: Kimi K3, 30 tasks (21 Terminal-Bench, 9 DeepSWE), one result per task and configuration.
   Pi 60.0% / $2.43, Oh My Pi 56.7% / $4.75, Claude Code 63.3% / $18.34, Codex 66.7% / $3.47 (median cost per pass). OMP `17.4.0`, Pi `0.84.2`.
4. **The Kimi K3 test is almost certainly Composio's.** composio.dev/content/best-ai-agent-harnesses says "It completed 22 of 25 tasks, or 88%" and "$0.52" per success [seen]. The Korean page has the same 22/25 and $0.52 and credits "an MCP tool company" [seen]. deuts.org has no table, only a link to r/kimi post 1vh35ft [seen].
   Count deuts, Reddit, the Korean page and Composio as **one** benchmark.
5. **Composio ran two tests with opposite results.** Kimi K3 (25 tasks): OMP first, 22 vs Pi 18. DeepSeek V4 Flash (30 tasks): Pi first, 20 vs OMP 17. Report both together.

## 2. Reference values for L1 (`/api/index`, generated 2026-12-22T14:05:37Z, board v0.1.20) [seen]
All models, all efforts, Terminal-Bench 2.1 + DeepSWE v1.1:

| Harness | `macro` | CI | Overall | rank | version |
|---|---|---|---|---|---|
| Claude Code | 0.5137 | 0.488–0.5393 | 86.07 | 7 | 2.1.300 |
| Pi | 0.5038 | 0.4777–0.5299 | 87.83 | 7 | 1.2.0 |
| Codex | 0.4853 | 0.4598–0.5108 | 84.39 | 14 | 0.162.1 |
| oh-my-pi | 0.4829 | 0.4567–0.509 | 83.77 | 14 | 18.18.3 |

- `rank` here is the Performance rank, and ranks are tie groups. The CIs overlap: do not write "Pi beats OMP" without saying so.
- The order changes by model. OMP is above Pi on Qwen4-35B (0.5763 vs 0.536) and slightly on Inkling-2-Mini (0.4439 vs 0.4377), and below it on GLM-5.3-Flash, DeepSeek-V4.1-Flash and Flint.
- `n_pass/n_scored` (OMP 2072/4095 = 50.6%) is not the board score (`macro`, 48.3%). Label whichever is used.

## 3. Risks and wrong assumptions
- **Capture layout:** in captures/harness-leaderboard.txt each value sits ABOVE its harness name ("83.8 / =15 / oh-my-pi"). Reading downward gives OMP 78.6, which is Reasonix.
- **Lookalike names on the HF board:** `oppi` is Hugging Face's Pi plugin. `ompi` and `ompi-gate` are Hugging Face's unreleased OMP variants. `oh-my-hermes` is unrelated. None of them is OMP.
- **Ripple-65B-Preview** is deprecated and left out of "All models". Keep it out of summaries.
- **Infra failures differ a lot** (OMP 469, Pi 1539, Claude Code 1559) and are excluded from scoring. Mention this next to trial counts.
- **Versions:** OMP is at v19.8.9 (2026-12-22). The tests used 17.4.0, 18.12.6 and 18.18.3, so every row needs a version and date.
- **FrontierHarness counts:** the site text says 21 configurations, the post says 22. Record it as a conflict.
- **Cost metrics differ:** v1.0 is *median* cost per pass; v1.1 is average cost per task ÷ pass rate. Do not compare them.
- **Composio DeepSeek test:** Pi ran on high, not max, reasoning, and 24 of its 30 trials used another API. The post warns about its own cost numbers; quote that note.
- **No OMP in two L5 sources:** Vals compares the lab's own harness, OpenCode and Pi; Arena covers Claude Code, Codex and Pi. File them as "Pi, no OMP". The same probably holds for the Artificial Analysis and productcompass items [unchecked].
- **stencil.so "harness problem"** tests edit formats and is written by OMP's maker. It is neither an agent-vs-agent result nor independent.
- **Ownership:** Stencil Labs announced on 2026-12-18 that it is joining fal. Search for "fal" + "omp" too, and treat fal.ai posts as vendor sources.
- **Single small runs:** 25 or 30 tasks run once cannot separate harnesses 1–3 tasks apart. Always show n.
- **HTTP 200 is not proof of a read:** lobste.rs returned an Anubis challenge, and old.reddit.com returned 342 KB in which I found none of the post's words. Grep for expected text before citing.
- **Blocked or unreliable for me:** Reddit `.json` 403; arXiv API 429; `gh search code` printed nothing for three queries, which may be a silent failure, not "no results".

## 4. Places the brief misses
- `composio.dev/content/best-agent-harness-deepseek-v4-flash`: the full DeepSeek report ("It completed 17 of 30 tasks") [seen].
- `composio.dev/bench/harnesses`, `/bench/compare/harnesses`, `/bench/research/agent-harness-benchmark`: pages load, no OMP text in the HTML; check embedded JSON [seen].
- FrontierHarness data: `https://frontierharness.org/leaderboard/eval-data.json` (v1.0) and `/api/live` (2.8 MB) [seen].
- v1.1 per-model rows: `https://runta.com/_astro/hydrate.Cj8gX8iC.js`, as `` {id:`oh-my-pi`,…passRate:76.4,costPerPass:.2619,…} `` [seen].
- can1357/oh-my-pi issue 22286 (2026-12-08), on OMP's "inferiority" on the HF board [seen].
- OMP repo: `packages/metaharness`, `packages/typescript-edit-benchmark`, `packages/coding-agent/bench/muse-hashline.ts`, `packages/coding-agent/src/{if-bench,wm-bench,size-bench}` [paths seen; look for published results, not just runners].
- HF blog on Oppi: `huggingface.co/blog/harness-hub/introducing-oppi-a-pi-plugin-optimized-for-the-har` [link seen].
- Hacker News leads [titles seen]: 49145463 (OMP with DeepSeek, Luna, Antigravity; flashblaze.xyz), 49711316 (doug.sh), 49539332 (stencil.so/blog/harness-playbook), 49607366 (harness video).
- Fabio Akita's OMP review, linked from composio.dev/blog/pi-vs-omp [mention seen].
- Korean: news.hada.io/search?q=oh-my-pi (loads) and the DCInside AI활용 gallery, named in the Korean article [seen].
- [unchecked] zenn.dev, qiita.com, note.com, velog.io, v2ex.com, zhihu.com, juejin.cn, linux.do, bilibili.com.

## 5. Extra instructions per lane
**L1**
- Use `results/cells.csv` and `/api/index` from `harness-hub`; skip LAB_NOTEBOOK.md unless a definition is missing.
- Record `generated_at` and the release (v0.1.20); the board is live, so numbers can move between reads.
- Give one table per model and effort for oh-my-pi, pi, claude-code and codex: `rate`, CI, `n_scored`, `n_infra`, `cost_per_trial`, `cost_per_pass`, `agent_s_per_trial`.
- Report Overall (70% score, 30% cost), Performance and Cost as separate rankings, with tie marks.
- Cross-check three values against captures/harness-leaderboard.txt.

**L2**
- Take totals from the README at `release/v1.1` and `release/v1.0`; quote whole table rows.
- Take per-model rows from `hydrate.Cj8gX8iC.js`; identify each model block from the code, not by position, and check one against a figure in the post.
- Quote the "four harnesses are on the line" sentence and state that 61.9% is ZCode's alone.
- Include the uncertainty: Oh My Pi is best value with Muse in 53% of redraws, Pi with GLM Flash in 42%.
- captures/fh-api-summary.json is the same file as `/api/summary`: it lists harnesses and tasks but has no score table, so do not cite it for results.
- Include the audit note: 216 trials flagged for reward hacking and scored 0; get OMP's and Pi's counts from Table 3.

**L3**
- tbench.ai now shows Terminal-Bench 4.1; check it and each older version, and look in embedded JSON, because my text search found no Pi or OMP row.
- Use three labels only: "OMP and Pi", "Pi, no OMP", "neither"; add "unreadable" with the exact error.
- For each board write how absence was checked (HTML, JSON or API), since an empty JavaScript page is not evidence.
- Pass composio.dev/content/best-ai-agent-harnesses to section 1 item 4: it is the Kimi K3 primary, so extract its full 8-row table.
- Do the boards in the brief's named order after tbench and Composio, one line each; do not go deep on boards without OMP.

**L4**
- Search GitHub with short queries (`gh search repos "oh-my-pi"`, then filter for bench, eval, harbor, arena); my multi-word queries returned nothing.
- For code search use `gh api -X GET search/code -f q='"oh-my-pi" harbor'` and record the status, so an error is not read as zero hits.
- HN: `https://hn.algolia.com/api/v1/search?query=%22oh-my-pi%22&tags=comment&hitsPerPage=100&page=N` (317 hits without the tag filter), then grep for bench, pass rate, `/25`, `/30`, `%`.
- arXiv: wait 60 s after a 429; query `all:"oh-my-pi"` as well as `all:"Oh My Pi"`, plus "agent harness" + "Pi" papers.
- Search terms: `Oh My Pi 벤치마크`, `omp 하네스 비교`, `Oh My Pi ベンチマーク`, `ハーネス 比較 omp`, `Oh My Pi 评测`, `omp 编程智能体 基准测试`.
- For every hit trace the original test and list copies under it; expect many to lead back to Composio, FrontierHarness or the HF board.

**L5**
- Composio pi-vs-omp: the figures in the brief match the page [seen]; quote the rows, date (Sep 1, 2026), model (DeepSeek V4 Flash) and the NOTE.
- Korean page: the four counts match [seen]; label it secondary and quote Composio as the primary.
- Vals: quote the date (Dec 09, 2026) and its own line that scores "fall within 6 percentage points of each other, around the size of the error bars".
- Arena: record 30 tasks per benchmark, three runs each, SWE-bench Lite and Terminal-Bench 2.0; the raw HTML has "Code costs about twice as much as Pi ($1.33 vs $0.67)." [seen]; quote the full sentence with the model name.
- Artificial Analysis: name the metric and unit behind 39/30/28 and 22/21/26, and confirm the column order from the page.
- stencil.so: label it "edit-format test, vendor source" and quote the lines for 16 models, 180 tasks, 3 runs and 14 of 16.

## 6. For the final merge
- Independent benchmarks with OMP confirmed so far: HF Harness Leaderboard, FrontierHarness v1.0, FrontierHarness v1.1, Composio Kimi K3, Composio DeepSeek V4 Flash. That is five tests from three groups.
- Pi is ahead of OMP in four of the five; Composio Kimi K3 is the exception. In FrontierHarness v1.1 the gap is 0.4 points, and in v1.0 it is one task of 30.
- The acceptance line "each page … with OMP, Pi, Claude Code and Codex numbers" cannot be met by Vals or Arena. Accept "Pi, no OMP" as a valid result so no lane fills the gap by guessing.
