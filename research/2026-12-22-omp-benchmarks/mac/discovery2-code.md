# L7 Discovery-2 (code lane) — AWS harness repo/forks, arXiv full-text, GitHub code search, Strands, MiniMax 230 tasks

Lane L7, read-only research, 2026-12-22 (all reads this date unless a source date is quoted).
Identity: Pi = Mario Zechner's coding agent (earendil-works/pi, formerly badlogic/pi-mono, pi.dev).
OMP = Oh My Pi (can1357/oh-my-pi, omp.sh, Stencil Labs). Ignored: seandavi/pi-freehand,
Inflection Pi, Raspberry Pi, oh-my-opencode (Oh-My-Opencode appears below only as a quoted row label).
Prior lanes read first (ADVISOR.md, discovery.md L4, boards.md L3, verify.md L5) to avoid repeating
known results; this file adds only new facts/corrections for tasks (a)–(e). Every number is quoted
from the raw source line shown; how each source was read is stated (gh API contents / raw.githubusercontent.com /
curl raw HTML / arXiv API / built-in browser capture). Conflicts are recorded as conflicts.
Derived arithmetic (my own means over committed per-task files) is labelled "derived" and never
presented as a printed page value.

**Built-in browser captures checked before finishing:** `captures/` contains only
`fh-api-summary.json`, `frontierharness.txt`, `harness-leaderboard.txt` (grep for
`aws-samples|mcp-gateway|2612.13801|strands`: 0 hits in all three). No capture file is relevant to
lane L7 tasks (a)–(e); no number below is sourced from a capture. Recorded here per instructions.

**New / corrected findings in this lane (summary):**

1. (a) Upstream `aws-samples/sample-agentic-coding-harness-benchmarks` at `8700250a498024412bfca991ef355573347a0c0b`
   ships **harness code + setup docs and zero `metrics.json`** (195 blobs, 0 metrics). All published
   numbers live in fork `aarora79/agentic-coding-harness-benchmarks` at `abdc7c80f5af74f797152fd93244e8cec927150b`
   (2,888 blobs, 1,154 `metrics.json`). The only same-model, same-dataset **OMP-vs-Codex** head-to-head is
   deliberately held off-frontier under `do-not-include/` (Qwen3.6-35B FP8: Codex 61.45 vs OMP 59.23).
   OMP-vs-Pi and OMP-vs-Claude-Code on the same dataset do **not** exist in either repo (different datasets).
2. (b) Full-text arXiv search found a **second** OMP-evaluating paper beyond MiniMax 2612.13801:
   SoL-Pi arXiv:2609.20519 Table 1/2 (EdgeBench 51 tasks, GPT-5.6 Sol + Opus 5). arXiv title/abstract
   API still returns 0 for `all:"oh-my-pi"` / `all:"Oh My Pi"` — both papers are full-text-only hits.
3. (c) `gh api search/code` for the five requested pairings returns large hit counts (18–1,104) but
   **no new published OMP-vs-Pi/CC/Codex results table**; every followed first-page hit is a copy of
   known primaries (Stencil edit-format table, RevCode's own GLM-5.2 run, Strands embed) or states
   "Not run" / no numbers. `gh search code` CLI itself failed with HTTP 403 rate-limit (exact error below).
4. (d) Strands' 8 benchmarks: only **SWE-bench Pro and Terminal-Bench 2.1 are coding benchmarks**;
   the plotted per-pair table covers only 6 benchmarks and **excludes both coding ones**. No
   per-benchmark OMP score for SWE-bench Pro / Terminal-Bench 2.1 is published in the blog or embed.
5. (e) MiniMax 230 tasks: paper text gives only a curated category list ("from public suites across
   software engineering, terminal and collaborative workflows, …"); **no per-suite counts, split, or
   task list** are given in §6.5, Appendix C.1, Table 19, or Appendix D.2. The 79-task suite and the
   Table 12 public suites are different sets — do not merge them.

---

## (a) aws-samples/sample-agentic-coding-harness-benchmarks and its forks

### A0. Fork list, lineage, commits (gh API, read 2026-12-22)

- Upstream repo (`gh api repos/aws-samples/sample-agentic-coding-harness-benchmarks`):
  `"full_name":"aws-samples/sample-agentic-coding-harness-benchmarks"`,
  `"description":"Run Claude Code with any foundation model on Amazon Bedrock (43 models) or a self-hosted model on EC2. Includes a HumanEval benchmark."`,
  `"created_at":"2026-04-14T22:31:00Z"`, `"pushed_at":"2026-12-21T09:10:28Z"`, `"default_branch":"main"`, `"forks_count":7`.
- Forks endpoint (`gh api repos/aws-samples/sample-agentic-coding-harness-benchmarks/forks?per_page=100`, 4 returned):
  `hasnocool/sample-agentic-coding-harness-benchmarks`, `aarora79/agentic-coding-harness-benchmarks`,
  `rarmist/sample-claude-code-multi-model`, `soh3n/sample-claude-code-multi-model`.
  **Conflict:** repo metadata says `"forks_count":7` but the forks endpoint returns 4. Recorded as-is; do not resolve.
- HEAD commits (`gh api repos/<r>/commits/main`):
  - upstream + hasnocool: `8700250a498024412bfca991ef355573347a0c0b` `2026-12-02T00:06:58Z` "Merge pull request #48 from aws-samples/feat/port-bedrock-pricing" (identical SHA — hasnocool is an exact upstream mirror at read time; tree: 195 blobs, 0 `metrics.json`, 0 `/(omp|pi|codex|claude-code)/` paths).
  - aarora79: `abdc7c80f5af74f797152fd93244e8cec927150b` `2026-12-02T06:21:45Z` (Amit Arora), `"parent":"aws-samples/sample-agentic-coding-harness-benchmarks"`, `"size":116951`. This is the research fork holding all data.
  - rarmist: `fb0c36a0ca4b1f6eb194dce43a15a0f4d0002502` `2026-07-07T00:14:48Z`; soh3n: `eed2000c8f8226e167b126a1c1ce19fba2af6270` `2026-06-26T14:12:19Z`. Both are pre-OMP-era forks (July/June 2026): trees contain only `bedrock/benchmark/results/humaneval_full_164/results_rescored.csv` and `humaneval_sonnet46/results_rescored.csv` as results files; **no omp/pi/codex harness dirs, no `metrics.json`**. Not read for numbers (no OMP content to read).

### A1. Upstream (aws-samples @ 8700250a4980…) — harness + docs, no scores

Read via `gh api repos/aws-samples/sample-agentic-coding-harness-benchmarks/contents/<path> -H "Accept: application/vnd.github.raw"`
and `git/trees/main?recursive=1` (195 blobs). Quoted lines:

- README harness list: "`--agent claude|pi|omp|kiro|codex|strands|strands-harness --skill swe2|swe3`" and
  "`agent` names the coding agent that drives the task and defaults to `claude`".
- Placeholder warning (upstream README, verbatim): "**Model names in the published results are indicative placeholders, not the models that were run.**" … "Every score, cost and completion count is the measured value — only the names are substituted, and no placeholder is a model you can select."
  **Correction to carry forward:** this warning is in upstream's README. The fork's `docs/results-index.md` and
  `harness-omp-swe3.md` use real-looking model ids (`claude-opus-5-5`, `qwen3.8-27b`, …) with no placeholder
  disclaimer in the files read. Whether fork names are real or substituted **cannot be determined from the fork
  docs read** — flag as unresolved provenance, cite scores as "as labelled in fork".
- `docs/omp-setup.md`: "Install and configuration reference for oh-my-pi (omp, omp.sh) as a coding-agent harness for this benchmark… Pick it per run with `--agent omp`." / "To pin a version, pass `--ref <tag>`. The results in this repo were produced with **v18.0.10**." / "omp is a fork of the pi coding agent" / "A single task's `omp-stream.jsonl` runs from 1 MB to 47 MB." / "Across 63 Bedrock tasks this did not recur systematically."
- `docs/codex-setup.md`: "`codex` does two jobs here… It is the **judge** that scores every benchmark run, always against Amazon Bedrock, and it is one of five **coding harnesses** (`--agent codex`)" and "`codex 0.153.4` removed the chat-completions wire" and "`npm install -g @openai/codex`" / "`codex --version    # >= 0.144 for the native amazon-bedrock provider`".
  Note: Codex-as-judge (`openai.gpt-5.6-sol`, high effort) scores **every** run in §A2/A3 tables below — the
  judge is a competing harness vendor's model (OpenAI). Quoted judge line from fork run-summaries: `"judge": {"model": "openai.gpt-5.6-sol", "provider": "codex-exec", "reasoning_effort": "high"}`.
- `benchmarks/swe-benchmark-data/README.md`: "**The skill stops at design and review - it does not implement the change.**" (v1 swe2 artefacts) and scoring: "Each of the 4 artifacts is scored 0–100 by an independent ChatGPT session (cross-lineage judge)." The fork's swe3 adds patch + implementation summary (6 artefacts, see A2).
- Missing upstream paths (exact error, `gh: Not Found (HTTP 404)` + `{"message":"Not Found","status":"404"}`):
  `docs/pi-setup.md`, `docs/claude-code-setup.md`, `docs/results-index.md`, `docs/results-swe3-v2.md`, `docs/results-swe3.md`, `docs/results-swe2.md` — upstream has none of the fork's results docs. (Pi wiring is via FAQ pages, not read for numbers.)

**Verdict for upstream:** a runnable benchmark harness (Amazon Bedrock / LiteLLM / self-hosted vLLM; datasets
`mcp-gateway-registry` v1 = 5 tasks, `mcp-gateway-registry-v2` = 21 tasks, Hello-World, cli-cli-v1) with
**zero published scores in-tree**. Discovery.md §9's "No OMP/Pi/CC/Codex score table was read in this lane"
is confirmed for upstream and now explained: scores exist only in the aarora79 fork.

### A2. Fork aarora79 — structure and the headline OMP table

Read via `gh api .../git/trees/main?recursive=1` at `abdc7c80f5af…` (2,888 blobs; **1,154 `metrics.json`**;
agent field counts over all metrics files: `omp 659, pi 159, codex 43, claude 42, kiro 25, strands 108,
strands-harness 84, ? 34` — my count over fetched files, all 1,154 fetched HTTP 200 from
`raw.githubusercontent.com/aarora79/agentic-coding-harness-benchmarks/abdc7c80f5af74f797152fd93244e8cec927150b/<path>`).

Results are kept **per (harness, skill, dataset)** and must not be merged across datasets (fork `docs/results-index.md`, quoted):
"Results are held per (harness, skill, dataset), and scores from different task sets do not merge." and
"The headline run is the **omp** harness driving the single-agent `/swe3` skill over the **`mcp-gateway-registry-v2`** dataset: 21 tasks, 24 models, every task scored 0-100 by an independent judge."
Task definition (same file): "Each task comes from a closed issue in agentic-community/mcp-gateway-registry, pinned to the release *before* the fix shipped" and tier split from `docs/results-swe3-v2.md`: "(5 trivial / 5 low / 6 medium / 5 high)".
Runs per task: **1** — `vend/swe-router/models.json`: `"runs_per_task": 1` and `"what_the_score_is": "Mean 0-100 score over the dataset's tasks. Each task is judged on six artifacts: a GitHub issue spec, a low-level design, an expert review, a testing plan, a patch, and an implementation summary."`; `docs/results-swe3-v2.md`: "**n=1 per model per task.**"
Judge: `openai.gpt-5.6-sol` high effort (`docs/results-swe3-v2.md`: "scored by the codex judge (`openai.gpt-5.6-sol`, high effort)"; `vend/swe-router/models.json` provenance `"measured_on": "2026-12-02"`, `"harness": "omp"`, `"skill": "swe3"`, `"dataset": "mcp-gateway-registry-v2"`).

**Headline table — `docs/harness-omp-swe3.md` @ abdc7c80f5af (24 models × 21 tasks, harness=omp, skill=swe3, dataset=v2).**
Quoted header: "# Results: oh-my-pi (omp) harness (swe3)" and "Benchmark results for every model run under the **oh-my-pi (omp)** coding agent with the **swe3** skill on `mcp-gateway-registry-v2`, generated from the committed `run-summary.json` files."
Quoted rows (Model | Mean score | Completed | Run cost | Cost basis) — full table has 24 rows; load-bearing rows:

> "| claude-opus-5 | 82.83 | 21/21 | … | $251.04 | metered (Bedrock) |"
> "| claude-opus-5-5 | 81.16 | 21/21 | … | $93.27 | metered (Bedrock) |"
> "| glm-5.3 | 80.11 | 21/21 | … | $147.83 | hardware-derived (p5en.48xlarge) |"
> "| claude-sonnet-5-5 | 79.49 | 21/21 | … | $55.02 | metered (Bedrock) |"
> "| ergo-1.0 | 79.31 | 20/21 | … | $56.05 | metered (Bedrock) |"
> "| qwen3.8-27b | 78.48 | 20/21 | … | $32.97 | hardware-derived (p5en.48xlarge) |"
> "| claude-haiku-5-5 | 72.69 | 20/21 | … | $3.05 | metered (Bedrock) |"
> "| claude-haiku-4-5 | 56.18 | 21/21 | … | $16.06 | metered (Bedrock) |"
> "| qwen3-coder-30b | 42.58 | 21/21 | … | $9.94 | hardware-derived (p5en.48xlarge) |"

Cost-basis warning (same file, verbatim): "\* **Cost basis differs by row and the dollars are NOT directly comparable.**" — metered Bedrock bills vs hardware-derived self-hosted figures must not be compared as raw dollars. Scoring rule (same file): "A task scoring 0 (missing/empty artifacts) is a model failure, excluded from the mean but counted in `Completed`."
Frontier summary (`docs/results-index.md`, quoted): "**claude-opus-5 tops quality at 82.83 for $11.95 a task.** `claude-opus-5-5` comes within 1.7 points at 81.16 for $4.44" and "Within the metered Bedrock rows alone the frontier is `claude-haiku-5-5` ($0.14, 72.69), `claude-sonnet-5-5` ($2.62, 79.49), `claude-opus-5-5` ($4.44, 81.16) and `claude-opus-5` ($11.95, 82.83)."
Machine table: `docs/metrics/pareto-frontier-omp-swe3.json` (`"harness": "omp"`, `"repo": "mcp-gateway-registry-v2"`) carries the same mean/cost-per-task pairs (e.g. `"model": "claude-opus-5", "mean_score": 82.83, "mean_cost_per_task": 11.9543, "n_scored": 21, "n_tasks": 21`).

Agent versions: **no per-run version field exists in any of the 1,154 `metrics.json`** (searched keys `agent_version|version|omp_version|…`: 0 hits; sample keys are `task, repo, ref, complexity, model, agent, provider, …, evaluation`). The only version statements are docs-level: OMP "The results in this repo were produced with **v18.0.10**" (`docs/omp-setup.md`, both repos) and one excluded run at "omp 18.1.15" (see A3). Pi / Claude Code / Codex harness versions are **unstated** in the fork docs read — record as unstated, do not borrow versions from other benchmarks.

Sample `metrics.json` files read verbatim (raw.githubusercontent.com @ abdc7c80f5af…):
- OMP: `benchmarks/swe-benchmark-data/claude-opus-5-5/omp/swe3/mcp-gateway-registry-v2/build-docker-images-from-uv-lock/metrics.json` — `"agent": "omp"`, `"model": "us.anthropic.claude-opus-5-5"`, `"run_started_at": "2026-10-02T17:20:00.624997Z"`, `"artifacts_produced": 6`.
- Pi: `benchmarks/swe-benchmark-data/claude-opus-5/pi/swe3/mcp-gateway-registry/migrate-ecs-env-vars-to-secrets-manager/metrics.json` — `"agent": "pi"`, `"model": "us.anthropic.claude-opus-5[1m]"`, `"run_started_at": "2026-08-05T08:22:52.807426Z"`.
- Claude Code (swe2): `benchmarks/swe-benchmark-data/claude-opus-5/claude-code/swe2/mcp-gateway-registry/migrate-ecs-env-vars-to-secrets-manager/metrics.json` — `"agent": "claude"`.
- Codex: `benchmarks/swe-benchmark-data/qwen.qwen3-coder-30b-a3b-instruct/codex/swe3/mcp-gateway-registry-v2/build-docker-images-from-uv-lock/metrics.json` — `"agent": "codex"`, `"model": "qwen.qwen3-coder-30b-a3b-instruct"`, `"run_started_at": "2026-09-11T16:30:32.159585Z"`.
Per-task score field: `evaluation.scores.<artifact>.total` (0–25 × 4 criteria) and `evaluation.task_score`; my derived means from these fields reproduce the printed `harness-*.md` means exactly where overlapping (e.g. omp claude-opus-5 derived 82.83 over 21 tasks = printed 82.83) — confirming the aggregation, see A4 for derived-only rows.

### A3. The only same-model OMP-vs-Codex head-to-head (held off-frontier) + excluded-run warnings

`benchmarks/swe-benchmark-data/do-not-include/README.md` @ abdc7c80f5af… (quoted verbatim):

> "| [omp](qwen3.6-35b-fp8/omp/swe3/mcp-gateway-registry-v2/run-summary.json) | 2026-09-10 | 21/21 | 59.23 | 10,186,260 | $0.5555 |"
> "| [codex](qwen3.6-35b-fp8/codex/swe3/mcp-gateway-registry-v2/run-summary.json) | 2026-09-11 | 21/21 | 61.45 | 4,850,652 | $0.2645 |"
> "codex scores 2.22 higher on half the tokens, so it costs half as much per task. The score gap is inside the noise: the paired per-task delta is +2.22 with sd 8.27, a 95% confidence interval of -1.32 to +5.75, and codex ahead on 11 of 21 tasks."
> "Both are excluded on **cost basis**, not on quality."

Setup quoted from same file: "Qwen3.6-35B-A3B in FP8 on a single L40S (`g6e.4xlarge`), running `/swe3` over `mcp-gateway-registry-v2`. Two harnesses sit side by side under this model, both scored by `openai.gpt-5.6-sol` at high reasoning effort against ref `1.23.0`" and confound: "Both runs used `MAX_MODEL_LEN=262144` against the BF16 run's 200000. A larger window means less auto-compaction…" Run-summary JSONs confirm: omp `"mean_task_score_excl_failed": 59.23, "num_scored": 21` (`…/do-not-include/qwen3.6-35b-fp8/omp/swe3/mcp-gateway-registry-v2/run-summary.json`, judge `"evaluated_at": "2026-09-10T00:17:49.439077Z"`); codex `"mean_task_score_excl_failed": 61.45` (`…/codex/…/run-summary.json`, `"evaluated_at": "2026-09-11T07:12:48.933312Z"`). n = 21 tasks × 1 run. **This is the only OMP-vs-Codex same-model/same-dataset comparison in the repo**; it is excluded from every frontier/chart by design ("Moving a model directory in or out of here is therefore the whole mechanism").

Second Codex run (published path, no OMP counterpart): `benchmarks/swe-benchmark-data/qwen.qwen3-coder-30b-a3b-instruct/codex/swe3/mcp-gateway-registry-v2/run-summary.json` — `"mean_task_score_excl_failed": 42.22, "num_scored": 19, "num_failed": 2`, judge `"evaluated_at": "2026-09-11T17:51:56.917789Z"`. My derived mean over its 21 per-task files incl. failed-task zeros is 38.20 (conflict explained by excl-failed rule; cite 42.22 as printed, n_scored=19).

Excluded identity-failure run (must not be cited as Haiku 5.5): same README — "A 21-task omp `/swe3` run over `mcp-gateway-registry-v2` on 2026-10-08, requested as `us.anthropic.claude-haiku-5-5` and **answered by Haiku 4.5 on every turn**. omp 18.1.15 had no Claude 5.5 entries in its catalog" and "| Mean over the 13 judged | 55.58, one of them a 0 |". Folder `do-not-include/claude-haiku-5-5-resolved-as-haiku-4-5/omp/swe3/` holds only 13 scored tasks (scan count in A4 shows it under the nested path). Do not merge with the published Haiku 5.5 row (72.69).

### A4. Per-harness tables that must NOT be compared across datasets (with derived Codex/Strands rows)

The fork publishes separate tables per harness; **OMP (v2, 21 tasks) vs Pi/Claude Code (v1, 5 tasks) are different datasets** — the repo itself forbids merging ("scores from different task sets do not merge"). Quoted cross-harness facts:

- Pi v2 (only 3 models, 21 tasks): `docs/results-swe3-v2.md` leaderboard — "| 1 | `claude-opus-5` | **77.62** | … | $5.83 | $122.33 | 21/21 |", "| 2 | `claude-sonnet-5` | **72.53** | … | $2.31 | $48.61 | 21/21 |", "| 3 | `claude-haiku-4-5` | **57.26** | … | $0.54 | $11.24 | 21/21 |". Same-file warning: "This page covers the same v2 dataset under the **pi** harness, 3 models. Different task sets and harnesses, so the scores here do not compare with it." [sic — same v2 dataset, different harness; the sentence contrasts with the OMP headline page]. So Pi-on-v2 **is** same-dataset as OMP-on-v2 for 3 models: claude-opus-5 Pi 77.62 vs OMP 82.83; claude-sonnet-5 Pi 72.53 vs OMP 76.97; claude-haiku-4-5 Pi 57.26 vs OMP 56.18 (all mean 0–100, judge gpt-5.6-sol high, n=21×1). Quote with dataset+harness labels; do not pool.
- Pi v1 / Claude Code v1 (5 tasks, `mcp-gateway-registry`): `docs/harness-pi-swe3.md` rows e.g. "| claude-opus-5 | 75.72 | 5/5 | … | $41.42 | metered (Bedrock) |"; `docs/harness-claude-code-swe3.md` rows e.g. "| claude-opus-5 | 70.76 | 5/5 | … | $120.25 | metered (Bedrock) |", "| kimi-k3 | 73.92 | 5/5 | … | $44.06 | hardware-derived (p6-b300.48xlarge) |". Cross-harness verdict (`docs/agentic-coding-swe-comparison-swe3.md`): "**Quality (mean score):** pi wins 6/12, Claude Code wins 5/12, 1 tie." / "**Cost per task:** pi wins 12/12, Claude Code wins 0/12." — Pi vs Claude Code only; **no OMP in that comparison**. Swe2 (multi-agent) tables exist for claude-code/pi only (e.g. pi claude-opus-5 swe2 77.00, 5/5).
- Derived-only rows (my means over committed `evaluation.task_score` values, failures scored 0 included — labelled derived, no printed table exists): codex `qwen.qwen3-coder-30b-a3b-instruct` swe3 v2 derived 38.20 over 21 files (printed excl-failed 42.22 over 19, see A3); strands/strands-harness v2 rows are printed in `docs/harness-strands-swe3.md` / `docs/strands-harness.md` (see (d) note). Full derived aggregation saved in work (1,154 files, 0 fetch errors); headline derived means match printed means (OMP opus-5 82.83, sonnet-5-5 79.49, haiku-4-5 56.18; Pi v2 opus-5 77.62) — use printed values for citation.

**Publisher / conflict note (a):** Publisher is the fork owner (Amazon-sample lineage; upstream is `aws-samples`, MIT-0 sample code). No competing harness is sold by the publisher; the judge is OpenAI's `gpt-5.6-sol` via Codex (vendor conflict to disclose: Codex-the-harness is also a contestant in A3). OMP's maker (Stencil Labs) does not run this benchmark.

---

## (b) Full-text arXiv search for "oh-my-pi" / "omp" as evaluated harness

Routes tried (all 2026-12-22, curl):
1. arXiv API title/abstract: `export.arxiv.org/api/query?search_query=all:%22oh-my-pi%22` → HTTP 200, `<opensearch:totalResults>0</opensearch:totalResults>`; `all:%22Oh My Pi%22` → 0; `all:%22oh my pi%22` → 0; `ti:%22harness%22 AND all:%22oh-my-pi%22` → 0. **Title/abstract search still finds nothing** — confirmed, not a new result.
2. arXiv API broad: `all:%22agent harness%22 AND all:%22Pi%22` → `<opensearch:totalResults>19</opensearch:totalResults>` (titles incl. SoL-Pi, git-harness, vHarness, HarnessTax, Freehand). HTML full-texts fetched for 9 candidates (`arxiv.org/html/<id>`, all HTTP 200) and grepped for `oh-my-pi` / `Oh My Pi` / `omp`:
   - **2609.20519 (SoL-Pi): 2 hits — NEW paper, see below.**
   - 2608.23953, 2612.05657 (HarnessTax), 2611.38421, 2609.34649, 2605.24220, 2610.35616, 2609.01481, 2611.40368: **0 hits** each.
   Remaining 10 of the 19 were not fetched (titles are theory/voice/security/compaction papers with no harness-evaluation table in title/abstract); recorded as not full-text-checked, not as zero.
3. Listing page: `arxiv.org/list/cs.SE/recent` HTTP 200 (93,056 B), `oh-my-pi` count 0.
4. MiniMax 2612.13801 HTML (own fresh fetch, HTTP 200, 2,135,727 B): `oh-my-pi` 9 hits, `Oh My Pi` 0 — full-text only, consistent with API 0.
5. Semantic Scholar API: `api.semanticscholar.org/graph/v1/paper/search?query=oh-my-pi…` → **HTTP 429** on first try and on retry after 60 s (and for `"Oh My Pi"` query): body `{"message": "Too Many Requests. Please wait and try again or apply for a key for higher rate limits. https://www.semanticscholar.org/product/api#api-key-form", "code": "429"}`. Recorded unreadable; no S2 numbers taken.

### B1. NEW: SoL-Pi paper evaluates Oh-My-Pi (arXiv:2609.20519)

- URL: https://arxiv.org/abs/2609.20519 — read via arXiv API (`id_list=2609.20519,2612.13801`, HTTP 200: `<totalResults>2</totalResults>`, `<title>SoL-Pi: Recursively Scaling Auto-Research Loops for Efficient Agent Harness</title>`, `<published>2026-09-17T14:58:29Z</published>`) and curl raw HTML `https://arxiv.org/html/2609.20519v1` (HTTP 200).
- Authors (API): Haozhe Liu, Tian Ye, Sensen Gao, Qihang Cao, Yitong Li, Mingchen Zhuge, Duomin Wang, Ruihua Zhang, Ping Luo, Jiawang Bian, Lei Zhu, Ligeng Zhu, Enze Xie, Song Han. Publisher = paper authors (academic; no harness vendor — SoL-Pi is their own Pi-derived research harness, a competing Pi fork in effect; disclose).
- Benchmark/tasks: EdgeBench public set. Quoted: "EdgeBench currently releases 51 of its 134 tasks as open source, and our evaluation uses this public set" and "Of EdgeBench's 51 public tasks, 11 are used for one-way acceptance of frozen candidates; the remaining 40 are reserved for final evaluation of generalization." Runs per task/task-time-limit for Table 1 rows are **not stated** in the fetched HTML text (searched: `one run|single run|runs per task|attempts` — no Table-1 run count found; only the unranked reference is labelled "@2h"). Record runs as unstated; n ≤ 51 tasks × 1 model (GPT-5.6 Sol). Harness versions for Oh-My-Pi/Pi/Codex: **unstated** in HTML read.
- **Table 1 rows (quoted verbatim from HTML strip; columns Harness | Backend | Total tokens (B) | Token Cost ($) | Avg. Score | Token Eff. ($/score)):**

> "Oh-My-Pi [ 32 ] GPT-5.6 Sol 0.1135 2.0448 0.0484 0.0168 2.2235 1,832 26.921 1.3347"
> "Pi [ 35 ] GPT-5.6 Sol 0.0011 2.1326 0.0141 0.0059 2.1538 1,339 44.833 0.5855"
> "Codex [ 30 ] GPT-5.6 Sol 0.0053 3.0287 0.0145 0.0052 3.0537 1,787 34.738 1.0086"

  (Token-traffic sub-columns Input/Cache R./Cache W./Output precede Total in the raw table; numbers above are in printed order.)
- Table 2 cross-model rows (quoted): GPT-5.6 Sol block repeats Codex/Pi above (no OMP row); Opus 5 block: "Claude Code [ 36 ] 0.0002 1.8116 0.1701 0.0226 2.0045 2,535 43.689 1.1377" / "Pi [ 35 ] 0.0000 2.3203 0.0348 0.0145 2.3697 1,741 44.756 0.7625" — **no OMP-under-Opus-5 row** (variation: OMP appears only under GPT-5.6 Sol).
- Paper's own comparison sentences (quoted): "The Efficiency point uses a total of 1.10 B tokens, 49.0% fewer than Pi, while retaining 93.7% of Pi's average score (42.0 vs. 44.8)." and abstract: "estimated hourly savings are $8.75–$13.50 relative to native Codex and Claude Code harnesses, and $4.36–$5.71 relative to Pi."
- Reading: on EdgeBench/GPT-5.6 Sol, Oh-My-Pi avg score 26.921 trails Pi 44.833 and Codex 34.738 in this paper's Table 1. This is a **vendor-adjacent** result (authors' SoL-Pi is built on Pi and wins their Table 1 at 42.003/47.208) — label as authors'-own-harness paper, single snapshot, versions unstated.
- Trace: primary = this arXiv paper. No other publication of this table was found in this lane (not in captures; code-search hits in (c) do not cite it).

### B2. MiniMax 2612.13801 — already known, full-text route confirmed

Discovery.md §1 already records Table 15 from the same HTML. This lane re-fetched `arxiv.org/html/2612.13801v1` (HTTP 200) and confirms the full-text-only status (API `all:"oh-my-pi"` = 0, HTML `oh-my-pi` = 9 hits). No correction to §1 numbers; task composition is task (e) below. arXiv:2612.11778 (workload counts, discovery.md §1b) was **not** re-fetched in this lane.

---

## (c) GitHub code search: "oh-my-pi" + pass rate / leaderboard / results.csv / SWE-bench / terminal-bench

Method (advisor §5 L4): `gh api -X GET search/code -f q=…` (records status, so errors are not read as zero),
plus `gh search code` CLI. All five API queries returned `"incomplete_results":false`:

| Query (`gh api search/code`) | total_count | First-page repositories (unique) | New OMP results table? |
|---|---|---|---|
| `"oh-my-pi" "pass rate"` | 454 | can1357/oh-my-pi, dxdyt/blog-web, mattbutlerengineering/ai-tooling, yysf1949/deepwhale, tuckerebc-max/map-the-agents, wjhuang88/talos, … (22 repos) | No — see below |
| `"oh-my-pi" leaderboard` | 1104 | cheaper-inference/OmniRoute, BuilderPulse, can1357/oh-my-pi (metaharness README), EmbraceAGI/awesome-chatgpt-zh, huggingface/oppi, strands-agents/harness-sdk, … (15 repos) | No |
| `"oh-my-pi" results.csv` (quoted phrase) | 18 | TechDufus/dotfiles, phatblat/cmt-eval, phatblat/evalkit, nizarfadlan/webscout, gabry848/agent-notifications, … (12 repos) | No |
| `"oh-my-pi" SWE-bench` | 886 | EmbraceAGI/awesome-chatgpt-zh, ArdurAI/ai-code-editor-almanac, hongsw/clawfit, microsoft/TokenEconomizer, strands-agents/harness-sdk, … (19 repos) | No |
| `"oh-my-pi" terminal-bench` | 956 | can1357/oh-my-pi, ayaan-gupta/RevCode, strands-agents/harness-sdk (embed), ArdurAI, … (14 repos) | No (RevCode is a different agent's own run) |

`gh search code` CLI: both invocations failed — exact error: `HTTP 403: API rate limit exceeded for user ID 5596095. If you reach out to GitHub Support for help, please include the request ID E392:40FE3:1001AAD:18E9A10:6B2A89AA and timestamp 2026-12-22 14:31:06 UTC.` (second query request `E393:245963:FDAD07:18BFFE1:6B2A89AA`, same 403). Exit code 1. Per advisor §3, earlier lanes' empty `gh search code` outputs are likewise **silent failures, not zero hits** — this lane's API-method counts above are the reliable figures. Two later `gh api search/code` calls (Strands xlsx hunt, §d) also hit the same 403 rate limit (requests `E493:21CB51:103334B:191F5A5:6B2A89DD`, `E494:87A2A:1005050:18E8027:6B2A89DE`, 2026-12-22 14:31:57–58 UTC) — recorded, not retried to completion.

Hits followed to source (via `gh api contents … Accept: application/vnd.github.raw`, HTTP 200 each):

1. **`mattbutlerengineering/ai-tooling/evaluations/oh-my-pi.md`** — explicitly **not** a benchmark run: "Method: inspected the repo, README, full recursive file tree, license, and maturity signals via the GitHub API and the npm registry API. Did NOT install or run it." and "The README's own benchmark table claims large per-model lifts purely from changing the edit tool (Grok Code Fast 1 6.7% → 68.3% edit success; Grok 4 Fast −61% output tokens; MiniMax 2.1× pass rate) — these are the project's self-reported numbers, not independently reproduced here." → copy of Stencil primary (discovery.md §7); count once, no new test.
2. **`dxdyt/blog-web/content/posts/oh-my-pi.md`** — verbatim mirror of can1357/oh-my-pi README (same 4-cell table: "Grok Code Fast 1 | 6.7% → 68.3%", "Grok 4 Fast | −61% tokens", "MiniMax | 2.1×"). Copy, not a test.
3. **`ArdurAI/ai-code-editor-almanac/tools/oh-my-pi.md`** — benchmark status table quoted: "| Accuracy | Not run | Pending SWE-bench / Exercism |" (all dimensions "Not run"). Explicit non-result.
4. **`hongsw/clawfit/docs/research-watch/2026-07-25-oh-my-pi-full-coding-agent-second-signal.md`** — research note; its own claim to verify: "no published benchmark vs. a direct competitor on the same SWE-bench task set". No OMP-vs-Pi/CC/Codex numbers.
5. **`ayaan-gupta/RevCode/docs/terminal-bench.md`** — a **different agent's own** Terminal-Bench 2 run (GLM-5.2): "54 of 87 tasks passed (62.1%), one trial per task" and "| **Passed** | **54 / 87 (62.1%)** — 54 / 89 (60.7%) if the two unrun tasks are counted as failures |". OMP appears only in "What changed (harness-level, from studying Terminus-2, Codex, OpenCode, oh-my-pi, deepagents and others)". **No OMP/Pi/CC/Codex run is reported** — do not cite RevCode's 54/87 as an OMP result. (Vendor note: RevCode author sells/competes as a harness builder studying OMP.)
6. **`strands-agents/harness-sdk/site/public/embeds/strands-harness-benchmarks.html`** — the Strands embed already in discovery.md §2; cross-confirmed in (d).
7. **`phatblat/cmt-eval`, `gabry848/agent-notifications` (results.csv query)** — docs mentioning a results.csv convention; no OMP scores in first-page snippets read. Not followed further (rate-limited); recorded as hits-without-numbers-found, not as proven-empty.

**Verdict (c):** no new published results table with OMP next to Pi/Claude Code/Codex was found via code search beyond primaries already recorded (Stencil edit-format, Strands embed, AWS fork §a). Counts above are search hits, not benchmarks.

---

## (d) Strands: which of the 8 benchmarks are coding benchmarks; per-benchmark OMP scores

Read via curl raw HTML `https://strandsagents.com/blog/we-ran-94000-trials-to-measure-the-cost-of-harness-choice`
(HTTP 200; text also in `work/l4/strandsblog.txt` from L4, re-grepped here) and embed
`https://github.com/strands-agents/harness-sdk/blob/main/site/public/embeds/strands-harness-benchmarks.html`
(via `work/l4/strands_embed.html`, 21,329 B).

Quoted scope (blog): "We analyzed roughly 94,000 benchmark trials across 8 benchmarks (ALFWorld, ContextBench, GAIA, LoCoMo, SWE-bench Pro, τ³-bench, Terminal-Bench 2.1, and WebShop), 12 models spanning Anthropic, OpenAI, and open-weight families, and 6 harnesses (Strands harness, OpenCode, Claude Code, oh-my-pi (OMP), Codex, and DeepSeek Harness)." and "The full dataset spans roughly 94,000 trials and 12 models; the matched subset plotted in the charts covers 82,400 trials across 9 models."

**Coding-benchmark classification (my labelling, based on the quoted names):**

| Benchmark (as named) | Coding? | Evidence / note |
|---|---|---|
| SWE-bench Pro | **Yes** | Software-engineering issue-resolution suite (name as quoted) |
| Terminal-Bench 2.1 | **Yes** | Terminal software-engineering tasks (name as quoted); **is** inside the plotted six averages (see below) |
| ContextBench | Borderline (context retrieval; used as launch benchmark) | In plotted six; not a code-generation pass test by name |
| ALFWorld | No (embodied text tasks) | Plotted |
| GAIA | No (general-assistant QA) | Plotted |
| LoCoMo | No (long-context memory) | In 8, **not** in plotted six |
| τ³-bench | No (tool-use dialogue) | Plotted |
| WebShop | No (web shopping) | Plotted |

**Per-benchmark OMP scores for the coding two: none published.** The embed's plotted points are averages over six benchmarks — alfworld, ContextBench, GAIA, WebShop, τ³-bench, Terminal-Bench 2.1 — i.e. SWE-bench Pro and LoCoMo (the 7th/8th of the blog's eight) are dropped, and Terminal-Bench 2.1 enters only inside the averages, never broken out. Quoted embed comment: "Per (harness × model) averages over the six benchmarks each pair completed (alfworld, ContextBench, GAIA, WebShop, τ³-bench, Terminal-Bench 2.1)." Quoted points (embed `POINTS`, re-grepped here):

> `{ h: "omp", m: "Claude Fable 5", s: 81.21, c: 1.2912 }`, `{ h: "omp", m: "Claude Opus 5", s: 82.74, c: 1.0189 }`, `{ h: "omp", m: "GPT-5.6 Luna", s: 62.48, c: 0.0421 }`, `{ h: "omp", m: "GPT-5.6 Sol", s: 79.13, c: 0.7398 }`

with substitution note: "Where bench-with-astra is missing one cell for an otherwise-complete pair, it is substituted from harbor-report-sep17.xlsx to complete the six: Claude Code + Fable 5 (Terminal-Bench), the four oh-my-pi points (ContextBench), and Codex + GPT-5.6 Terra (alfworld)." Headline: "In matched comparisons over the six launch benchmarks, Strands harness cost 32.1% less than pooled rival harnesses (rounded to 32%) and scored 63.1% versus 61.6%."

Blog-level OMP aggregates (quoted): "On OpenAI models, Strands harness has both the lowest estimated cost (~$0.20 per trial) and the highest accuracy (71.02%). The priciest harness, OMP (~$0.49), scores 69.73%." No SWE-bench-Pro-only or Terminal-Bench-only OMP number appears in blog or embed as read.

Source spreadsheets (`bench-with-astra.xlsx`, `harbor-report-sep17.xlsx`) were **not readable in this lane**: GitHub code search for them hit HTTP 403 rate limit (exact errors in (c)); the embed references `ariel-calculation.md` which was not fetched. Recorded as unreadable, not as nonexistent.

**AWS-fork Strands note (different test, §a):** the aarora79 fork's `strands`/`strands-harness` harnesses on mcp-gateway-registry-v2 (21 tasks) are a *separate* Strands evaluation from Strands-the-vendor's Harbor analysis above. Quoted (`docs/strands-harness.md`): "| claude-opus-5-5 | 81.16, 21/21, $4.44 | 81.21, 21/21, $2.46 | 80.80, 21/21, $2.42 |" (columns omp / `--agent strands` / `--agent strands-harness`) and "On Opus 5.5 it matched omp's score at 55% of the cost". Publisher here is the AWS-sample fork owner, not Strands (AWS). Do not merge the two Strands threads.

---

## (e) MiniMax arXiv:2612.13801 — what the 230 tasks are

Source: curl raw HTML `https://arxiv.org/html/2612.13801v1` (HTTP 200, 2,135,727 B, fetched fresh this lane; identical size to L4's copy). All quotes below from that HTML (tags stripped).

**§6.5 definition (the only task-set description given):**

> "Because many public benchmarks test standalone model intelligence rather than joint model-and-harness capability, we curate 230 tasks that heavily exercise the harness from public suites across software engineering, terminal and collaborative workflows, computer and artifact use, cybersecurity, deep web search, tool-assisted reasoning, and multimodal understanding (hereafter the 230-task benchmark)."

**Appendix D.2 (configuration, quoted):** "All eight harnesses in Table 15 share the same M4 checkpoint, 230-task specification, task timeouts, frozen verifiers, and scheduler concurrency 250." … "at snapshot capture one trailing task each in MiniMax Code and pi was still running (229/230 completed; once both finished, full 230-task scores are 57.75% and 53.99%, giving ΔQ = −0.43 pt [−3.47, +2.61] vs. Claude Code)."

**Table 19 inventory (quoted row):** "230-task benchmark 230 tasks Curated from public suites § 6.5" — listed alongside (different sets): "Eight-group attention suite 24 tasks (16 bin. + 8 GDPval)", "Coordinator–worker suite 111 tasks 9 suites (App. F.2)", "79-task general-work suite" (Appendix C.1: "Tasks span eleven workflow families and nine capability tags, with goals, inputs, deliverable contracts, and executable/rubric binary items … locked prior to agent execution").

**What is NOT in the paper (searched this lane):** no per-suite counts summing to 230, no split (train/test/dev), no task-ID list, no mapping of the eight §6.5 categories to counts. Appendix C.1 covers Tool Search / perception holdout / the 79-task suite only — **the 230-task set has no appendix task-set section**. Table 12's public suites (DeepSWE 113×4, Terminal-Bench 2.1 89×5, OSWorld 2.1 108×2, WebArena Verified 210×1, etc.) are MiniMax Code's *internal* public-benchmark evaluations, a different set from the curated 230 (§6.2 vs §6.5) — do not sum Table 12 to explain the 230.

**Answer to (e), strictly from the paper:** source = "curated … from public suites" (unnamed); type = the eight categories quoted above; split = none stated (single snapshot, 230 tasks × 1 run, "single run" per Figure 26 caption: "Score versus candidate tokens per assigned task across eight harnesses on one M4 checkpoint (230 tasks, single run)"). Any finer breakdown would be inference — none is offered here.

Vendor note: MiniMax sells both the M4 model and MiniMax Code harness (Table 15 ranks its own harness 3rd of 8). Table 15 numbers themselves are discovery.md §1 (OMP 18.2.7 57.64%, Pi 0.80.7 54.19%, Claude Code 2.1.280 58.18%, Codex 0.153.4 56.90%) — not repeated as new here beyond the 229/230 completion correction quoted above (full-230 MiniMax Code 57.75%, Pi 53.99%).

---

## Unreadable / incomplete — exact errors (consolidated)

- **Semantic Scholar API** `https://api.semanticscholar.org/graph/v1/paper/search?query=oh-my-pi&limit=20&fields=…` — HTTP **429**, body `{"message": "Too Many Requests. Please wait and try again or apply for a key for higher rate limits. https://www.semanticscholar.org/product/api#api-key-form", "code": "429"}`. Retried after 60 s (same 429); `"Oh My Pi"` query also 429. No S2 results obtained.
- **`gh search code` CLI** (`"oh-my-pi" "pass rate"`, `oh-my-pi SWE-bench`) — `HTTP 403: API rate limit exceeded for user ID 5596095… request ID E392:40FE3:1001AAD:18E9A10:6B2A89AA … timestamp 2026-12-22 14:31:06 UTC` (exit 1). Same 403 (requests E493/E494, 14:31:57–58 UTC) blocked the Strands spreadsheet code searches in (d).
- **Upstream aws-samples missing docs** — `docs/pi-setup.md`, `docs/claude-code-setup.md`, `docs/results-index.md`, `docs/results-swe3-v2.md`, `docs/results-swe3.md`, `docs/results-swe2.md` via `gh api contents`: `{"message":"Not Found","documentation_url":"https://docs.github.com/rest/repos/contents#get-repository-content","status":"404"}` + `gh: Not Found (HTTP 404)`. (Expected absences — fork-only docs — recorded for completeness.)
- **arXiv full-text backlog** — 10 of 19 papers from `all:"agent harness" AND all:"Pi"` (totalResults 19) were not HTML-fetched/grepped in this lane (theory/voice/security titles). Their OMP status is **unchecked**, not zero. The 9 fetched are listed in (b).
- **Strands source spreadsheets** — `bench-with-astra.xlsx` / `harbor-report-sep17.xlsx` / `ariel-calculation.md`: not located/read (403 above); per-benchmark SWE-bench Pro numbers, if they exist locally, were therefore not obtained.
- **Fork provenance gap** — aarora79 model-name authenticity (upstream placeholder warning vs fork real-looking ids, §A1) and Pi/Claude Code/Codex harness versions per run: **unstated in sources read**; `metrics.json` files carry no version field (searched, 0 hits over 1,154 files).

## Bottom line for the merge

- (a) AWS upstream = harness only (0 metrics @ 8700250a4980). Fork aarora79 @ abdc7c80f5af holds the data: OMP headline 24 models × 21 tasks (opus-5 82.83 top); Pi-on-v2 same-dataset for 3 models (opus-5 77.62, sonnet-5 72.53, haiku-4-5 57.26 vs OMP 82.83/76.97/56.18); Pi-vs-Claude-Code v1 (5 tasks) is proxied in the fork's own comparison (pi wins cost 12/12); sole OMP-vs-Codex = do-not-include FP8 pair (59.23 vs 61.45, CI spans 0). All n=1/task, judge=gpt-5.6-sol (OpenAI) — disclose.
- (b) New second full-text arXiv OMP paper: SoL-Pi 2609.20519 Table 1 (EdgeBench 51, GPT-5.6 Sol: OMP 26.921 < Codex 34.738 < Pi 44.833). API title search remains 0 for both papers.
- (c) Code search: 5 pairings = 18–1,104 hits, **zero new results tables**; followed hits are copies or explicit "Not run".
- (d) Strands coding benchmarks = SWE-bench Pro + Terminal-Bench 2.1; plotted six exclude SWE-bench Pro (TB 2.1 only inside averages); **no per-benchmark OMP score published** in blog/embed.
- (e) MiniMax 230 = curated-from-public-suites, eight categories quoted, no counts/split/list in paper; 79-task and Table-12 sets are different sets.
