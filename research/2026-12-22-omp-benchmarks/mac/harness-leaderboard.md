# Harness Leaderboard — oh-my-pi vs Pi (vs Claude Code, Codex)

Lane L1. Target: `https://huggingface.co/spaces/joelniklaus/harness-leaderboard`.
Board release **v0.1.20**, `generated_at` **2026-12-22T14:05:37Z** (live API snapshot; bucket copy
`2026-12-22T11:59:46Z`, same leaderboard values — see §2). All numbers below are quoted from the
raw payloads listed in §2; no number was inferred. Scratch files are in `work/l1/`.

**Headline (All-models view, `_all` effort, Ripple excluded — see §4):** oh-my-pi macro
0.4829 [0.4567, 0.509], Pi 0.5038 [0.4777, 0.5299], Claude Code 0.5137 [0.488, 0.5393],
Codex 0.4853 [0.4598, 0.5108]. Per-model / per-effort / per-benchmark rows are in §5–§6.

## 1. Identity, redirect, last commit

- Requested URL `https://huggingface.co/spaces/joelniklaus/harness-leaderboard` returns
  **HTTP 307** with `location: /spaces/harness-hub/harness-leaderboard` (curl `-I -L` headers,
  2026-12-22T14:06:09Z). The API URL redirects the same way:
  `https://huggingface.co/api/spaces/joelniklaus/harness-leaderboard` → **HTTP 307**
  `location: /api/spaces/harness-hub/harness-leaderboard`, then **HTTP 200**.
- Canonical Space (HF API, curl raw):
  `https://huggingface.co/api/spaces/harness-hub/harness-leaderboard` — `"id": "harness-hub/harness-leaderboard"`,
  `"author": "harness-hub"`, `"sha": "d1d38b5fd5f1fe1107d58fba65fcea9586b50ba2"`,
  `"lastModified": "2026-12-22T11:02:14.000Z"`, `"createdAt": "2026-10-15T06:00:13.000Z"`,
  `"host": "https://harness-hub-harness-leaderboard.hf.space"`.
  Saved as `work/l1/hf_space.json` (12,013 bytes).
- **Space last commit:** `d1d38b5fd5f1fe1107d58fba65fcea9586b50ba2` at
  **`2026-12-22T11:02:14.000Z`** — `"title":"deploy main: Merge pull request #309 from huggingface/vtcode-headless-permissions (git bd87f04)"`
  (HF API `.../commits/main?limit=20`, curl raw, HTTP 200; `work/l1/hf_commits.json`).
  Previous commits that day: `044ebd86…` 2026-12-22T10:47:02.000Z (#305) and
  `91448f02…` 2026-12-22T10:28:05.000Z (#306). Runtime `"stage": "RUNNING"`, `"current": "cpu-basic"`.
- `hlb/config.py` (raw, HTTP 200) explains the move:
  > `BUCKET = "harness-hub/harness-leaderboard"` … `# The board lives in the harness-hub org since 2026-12-01 … the Space and the public bucket moved there; the Hub redirects the old Space, bucket, API and git URLs, but not the old app host (joelniklaus-harness-leaderboard.hf.space answers 404).`
  > `MOVED_BUCKETS = {"joelniklaus/harness-leaderboard": BUCKET}`
  > `STAGING_BUCKET = "harness-hub/harness-leaderboard-private"` … `PUBLISHED = "index/public.json"` … `RUNS_INDEX = "index/runs.json"`
- Live app host: `https://harness-hub-harness-leaderboard.hf.space/`. `/api/latest` (curl raw,
  HTTP 200) at 2026-12-22T14:07:46Z:
  `{"generated_at":"2026-12-22T14:05:37Z","rest":"/page-data/96ae0bf6eedff339e465.json"}`
  (85 bytes; `work/l1/api_latest.json`). Board version in the payload: `"version": "0.1.20"`;
  `CHANGELOG.md` raw line: `## v0.1.20 (2026-12-20)`.

## 2. How the page was read (URLs + method)

The Space is a Docker/FastAPI app (`space/app.py`, raw HTTP 200, 121,167 bytes). Relevant code:

> `@app.get("/api/index")` … `if not owner:  # everyone else gets the precomputed public board`
> `return page.respond(request) if page else JSONResponse({"generated_at": None})`

> `@app.get("/api/latest")` … `body = {"generated_at": ..., "rest": parts[2] ...}  # the URL the page's inline board names`

Data source chain traced in code (`space/app.py` + `hlb/config.py` + `hlb/bucket.py` + `hlb/results.py`, all raw HTTP 200):

1. `hlb/bucket.py` reads/writes HF **Buckets** via `HfApi` (`BUCKETS = (config.BUCKET, config.STAGING_BUCKET)`);
   public bucket **`harness-hub/harness-leaderboard`**, staging (private) bucket
   `harness-hub/harness-leaderboard-private`. `config.py`: `BUCKET = "harness-hub/harness-leaderboard"`.
2. The deployed Space publishes the full filtered board to the public bucket at
   **`index/public.json`** (`PUBLISHED = "index/public.json"`; `bucket.write_json(PUBLISHED, public)`),
   and serves the slimmed public view at **`/api/index`**. It also writes the public
   **`results/`** folder (`results/index.json`, `results/cells.csv`, `results/trials.csv.gz`,
   per-cell `summary.json`/`trials.csv`; `hlb/results.py`: `ROOT = "results/"`, `INDEX = ROOT + "index.json"`).
3. Bucket files are downloadable without auth via
   `https://huggingface.co/buckets/harness-hub/harness-leaderboard/resolve/<path>` (HTTP 200,
   redirects to CDN). Verified paths: `index/public.json`, `results/cells.csv`,
   `results/index.json`, `results/README.md`, `results/<harness>/<model>_<effort>/summary.json`,
   `results/<harness>/<model>_<effort>/<benchmark>/summary.json`.

Fetches made with `curl -sS -L` (all HTTP 200 unless shown in §8):

| What | URL | Saved as | Size |
|---|---|---|---|
| Space API | `https://huggingface.co/api/spaces/harness-hub/harness-leaderboard` | `work/l1/hf_space.json` | 12,013 B |
| Tree (recursive) | `https://huggingface.co/api/spaces/harness-hub/harness-leaderboard/tree/main?recursive=true&expand=true` | `work/l1/hf_tree.json` | 15,429 B |
| Commits | `https://huggingface.co/api/spaces/harness-hub/harness-leaderboard/commits/main?limit=20` | `work/l1/hf_commits.json` | 6,855 B |
| App code | `https://huggingface.co/spaces/harness-hub/harness-leaderboard/raw/main/space/app.py` | `work/l1/app.py` | 121,167 B |
| Config | `…/raw/main/hlb/config.py` | `work/l1/config.py` | 99,085 B |
| Bucket code | `…/raw/main/hlb/bucket.py` | `work/l1/bucket.py` | 29,691 B |
| Results code | `…/raw/main/hlb/results.py` | `work/l1/results.py` | 36,942 B |
| Harnesses registry | `…/raw/main/hlb/data/harnesses.json` | `work/l1/harnesses.json` | 57,450 B |
| Models registry | `…/raw/main/hlb/data/models.json` | `work/l1/models.json` | 177,605 B |
| Benchmarks registry | `…/raw/main/hlb/data/benchmarks.json` | `work/l1/benchmarks.json` | 78,027 B |
| README / CHANGELOG | `…/raw/main/README.md`, `…/raw/main/CHANGELOG.md` | `work/l1/README.md`, `work/l1/CHANGELOG.md` | 9,535 B / 257,217 B |
| Board HTML | `…/raw/main/space/static/board.html` | `work/l1/board.html` | 271,236 B |
| **Live board JSON** | `https://harness-hub-harness-leaderboard.hf.space/api/index` | `work/l1/api_index.json` | 1,233,630 B |
| Live latest | `https://harness-hub-harness-leaderboard.hf.space/api/latest` | `work/l1/api_latest.json` | 85 B |
| Bucket board | `https://huggingface.co/buckets/harness-hub/harness-leaderboard/resolve/index/public.json` | `work/l1/bucket_public.json` | 7,302,137 B |
| Bucket cells | `…/resolve/results/cells.csv` | `work/l1/bucket_cells.csv` | 87,964 B (393 lines incl. header) |
| Bucket index | `…/resolve/results/index.json` | `work/l1/bucket_results_index.json` | 966,718 B |
| Bucket README | `…/resolve/results/README.md` | `work/l1/bucket_results_readme.md` | 5,419 B |
| Sample summaries | `…/resolve/results/oh-my-pi/GLM-5.3-Flash_low/summary.json` (+ `/deep-swe/summary.json`) | `work/l1/sample_summary.json`, `work/l1/sample_cell_summary.json` | 1,534 B / 916 B |

Bucket API probes (curl raw): `GET https://huggingface.co/api/buckets/harness-hub/harness-leaderboard`
→ HTTP 200 `{"id":"harness-hub/harness-leaderboard","author":"harness-hub","private":false,"createdAt":"2026-10-15T06:00:12.000Z","updatedAt":"2026-12-22T12:59:57.486Z",…}`;
tree `…/tree/results?recursive=false` → HTTP 200 listing `results/cells.csv` (87,964 B),
`results/index.json` (966,718 B), `results/trials.csv.gz` (12,109,975 B) and per-harness dirs
incl. `results/oh-my-pi`, `results/pi`, `results/claude-code`, `results/codex`;
tree `…/tree/index?recursive=false` → HTTP 200 listing `index/public.json` (7,302,137 B,
mtime `2026-12-22T11:59:52.083Z`) and `index/runs.json` (2,571,178 B).
Note: `…/tree/main?recursive=true` on the bucket returned HTTP 200 `[]` (buckets have no `main` ref) — recorded, not used.

**Consistency checks performed** (all from the saved files above; scripts inline in session, outputs quoted):

- Live `/api/index` fetched **twice** (14:06Z and 14:07Z): byte-identical
  (`232…` SHA prefix `aa92b601d5333ea2`, 1,233,630 B each), `generated_at` `2026-12-22T14:05:37Z` both times.
- Bucket `index/public.json`: `generated_at` `2026-12-22T11:59:46Z`, 7,302,137 B.
  **Leaderboard equality:** `api_index.leaderboard == bucket_public.leaderboard` → `True`
  (same values; the two files differ only in `generated_at`/slimming — live API is the slimmed
  `wire_view`, bucket file is the full `public` board).
- `results/cells.csv` vs `/api/index`: all **64 target cells** (4 harnesses × 8 setups × 2 benchmarks)
  match on `rate, ci, n_tasks, n_trials, n_scored, n_pass, n_infra, cost_usd, cost_per_trial,
  cost_per_pass, tokens_per_trial, calls_per_trial, agent_s_per_trial, setup_score (=macro),
  setup_ci, setup_rank` — **0 mismatches**. Example raw CSV line:
  `oh-my-pi,zai-org/GLM-5.3-Flash,low,deep-swe,results/oh-my-pi/GLM-5.3-Flash_low/deep-swe/,0.4414,0.3513,0.5354,108,108,334,324,143,10,59.77,0.1822,0.4129,4426000.0,87.19,1215.0,0.5463,0.479,0.6137,13,0.1.20`
- `results/index.json`: `"release": "0.1.20"`, `"schema_version": 1`, `"cells": 392`, `"setups": 196`,
  `"runs": 599`; setup rows match `/api/index` (e.g. claude-code GLM high setup
  `{"macro": 0.615, "ci": [0.5479, 0.6821], "cost_usd": 136.9, … "versions": ["2.1.300"], …}`).
- Per-cell `summary.json` spot-check matches both (oh-my-pi GLM low deep-swe:
  `"rate": 0.4414, "ci": [0.3513, 0.5354], "cost_usd": 59.77, … "versions": ["18.18.3"]`, `"release": "0.1.20"`).
- HF datasets with author `joelniklaus` (curl raw, HTTP 200, `work/l1/hf_datasets.json`, 32 datasets):
  **no harness-leaderboard dataset** — the data lives in the Bucket, not a Dataset repo.
  Datasets under `harness-hub` (HTTP 200) are likewise unrelated (UltraTerminal, agent-bundles, …).

**Built-in browser capture:** `captures/harness-leaderboard.txt` (50,480 B, 1,346 lines) exists and
was used. Its header: `Built-in browser capture 2026-12-22T14:1xZ of https://harness-hub-harness-leaderboard.hf.space/ (huggingface.co/spaces/joelniklaus/harness-leaderboard now redirects to huggingface.co/spaces/harness-hub/harness-leaderboard)`.
It shows the default **All-models** view at `v0.1.20`. Cross-checks against the payload are in §7.
`ADVISOR.md` (11,405 B) appeared in the folder at 01:09 while this lane was running and was read and applied: its §2 reference values match the payload below exactly (see cross-check in §7 note); its L1 instructions (use `cells.csv` + `/api/index`, record `generated_at`/release, separate Performance/Cost rankings with tie marks, label `n_pass/n_scored` vs `macro`) are followed. Advisor findings for other lanes (FrontierHarness, Composio) are out of scope here.

## 3. What the numbers mean (raw definitions, quoted)

From `results/README.md` (bucket, raw) and `README.md` (Space raw) and `board.html` (raw):

> `A cell's pass rate (`rate`) is the mean over its tasks of each task's share of passed attempts; the setup's score (`macro`) is the mean of its benchmarks' rates.`

> `Score.` The headline score is the macro-average resolve rate across benchmarks, with a 95% CI. Infra failures are retried, then excluded and reported separately.`

> `pass`: the verifier's reward is 1 (`verdict_reason` `reward`). … `infra-excluded`: … Shown in the board's error rate, not scored.`

> `The board computes a 95% confidence interval for the difference in their scores, from a bootstrap over tasks. If that interval includes zero, … tied: the first group is the leader and every harness tied with it` (board.html Method).

> `The Overall chart gives performance 70% and cost per trial 30% by default … a harness's score as a share of the best score in the view and the cheapest cost per trial in the view as a share of its own, both out of 100, weighted and added.`

- Stage: **`full`** only on the public board (`PUBLIC_STAGES = {"full"}` in `app.py`;
  `attempts: {"smoke": 1, "pilot": 1, "full": 3}` in payload config). Each task gets **3 attempts**;
  `n_scored` counts scored attempts (excl. `n_infra`), `n_pass` counts passes among scored.
  `rate` is **not** `n_pass/n_scored` (it is the per-task mean; e.g. oh-my-pi GLM-low deep-swe
  `n_pass=143, n_scored=324` but `rate=0.4414` with `passed=47.67` task-equivalents).
- Benchmarks (payload `config.benchmarks`, raw):
  `terminal-bench-2.1`: `"display": "Terminal-Bench 2.1"`, `"commit": "d49e28f1e4ddd13d289e85a5f312a66750951932"`,
  `"n_upstream": 89`, full subset **87** tasks (2 excluded: `qemu-startup`, `qemu-alpine-ssh`).
  `deep-swe`: `"display": "DeepSWE v1.1"`, `"commit": "0b9fabbb63b9104d678fe965e1632f2dd9eaa2ea"`,
  `"n_upstream": 113`, full subset **108** tasks (5 excluded, listed in payload).
  Per setup: 108×3 + 87×3 = **585 scored** (`195` tasks × 3).
- Models (payload `config.models` keys): `zai-org/GLM-5.3-Flash`, `deepseek-ai/DeepSeek-V4.1-Flash`,
  `RecursiveSI/flint`, `ricursiveAI/Ripple-65B-Preview` (**deprecated** — `"deprecated": {"version": "0.1.17", …}`;
  README: `Ripple-65B-Preview … is deprecated: its cells mix two tool-call parsers, so its own results stay on the board but no longer count in All models.`),
  `thinkingmachines/Inkling-2-Mini`, `Qwen/Qwen4-35B-A3B-FP8`.
  Efforts present in payload: GLM/DeepSeek `low, high`; Flint/Ripple `default`; Inkling `max`; Qwen4 `high`.
  Cost: `cost_usd` = metered tokens × board price (cheapest checked provider list price; endpoint models
  priced per-token from GPU-hour/load-test — see README `Cost and time`); `cost_per_trial` / `cost_per_pass`
  as in payload. Time: `agent_s_per_trial` (Harbor timer) and `model_s_per_trial` (seconds waiting for model),
  per scored trial.

Agent versions (payload `config.harnesses[].version`, raw; also `versions` per cell):

- oh-my-pi: `{"display": "oh-my-pi", "vendor": "Stencil Labs", … "version": "18.18.3", "command": "omp --print --mode json --model hlb/<model> --thinking <effort> -- <task>"}`
- Pi: `{"display": "Pi", "vendor": "Earendil", … "version": "1.2.0", … "deviations": "… each install took the newest: the board's Pi trials ran them at 1.3.0 (99.5% of the GLM-5.3-Flash trials, 95.6% of the DeepSeek-V4.1-Flash ones) or 1.4.0 (the rest, and every Flint trial)."}`
  (Cell `versions` still reads `["1.2.0"]`; the 1.3.0/1.4.0 library detail is in `deviations` only.)
- Claude Code: `{"display": "Claude Code", "vendor": "Anthropic", … "version": "2.1.300"}`
- Codex: `{"display": "Codex", "vendor": "OpenAI", … "version": "0.162.1", "public_adapter": "responses-bridge@7011f496679d", …}`
  (Registry `harnesses.json` raw: `"version": "0.162.1"`, `"adapter": "responses-bridge"`.)

`rank` = score tie-group rank within the setup (tied share a rank, e.g. `=1`); `overall_rank` =
Overall-index (70/30) rank in the same view. `group`/`overall_group` are the tie-group numbers.
All four target harnesses are `complete: true` in every setup below.

## 4. Overall (All-models) rows — `_all` model

Payload node `leaderboard._all.stages.full.efforts[_all|high|low].harnesses[h]`.
`_all` macro = equal-weight mean of the five non-deprecated models' `_all` macros
(verified: e.g. oh-my-pi `(0.5619+0.6125+0.2198+0.4439+0.5763)/5 = 0.48288 ≈ 0.4829`;
including Ripple would give 0.4754 ≠ reported). `n_scored` 4095 = 5 models × 585; per-benchmark
`n_tasks` 756 (deep-swe) / 609 (TB) = task×models summed over the 5 models (see table after).

**Caution (raw CIs overlap — do not read as a clean separation):** oh-my-pi `_all` CI [0.4567, 0.509] overlaps Pi [0.4777, 0.5299], Codex [0.4598, 0.5108] and Claude Code [0.488, 0.5393]. `n_pass/n_scored` is **not** the board score (e.g. oh-my-pi 2072/4095 = 50.6% ≠ `macro` 48.29%; Pi 2195/4095 = 53.6% ≠ 50.38%) — `macro`/`rate` (§3 definition) is the score; `n_pass`/`n_scored` are raw counts. Infra counts differ sharply and are excluded from scoring (oh-my-pi 469, Pi 1539, Claude Code 1559, Codex 1027 at `_all`) — keep them next to trial counts.

| Harness | Ver. | Effort | macro (pass rate) | macro 95% CI | Overall | Overall CI | rank | overall_rank | n_trials | n_scored | n_pass | n_infra | cost_usd | cost/trial | cost/pass | agent_s/trial | model_s/trial | tokens/trial | calls/trial |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| oh-my-pi | 18.18.3 | _all | 0.4829 | 0.4567–0.509 | 83.77 | 80.39–86.23 | 14 | 15 | 4564 | 4095 | 2072 | 469 | 507.4 | 0.1158 | 0.3362 | 1581.0 | 1378.0 | 13330000.0 | 105.3 |
| Pi | 1.2.0 | _all | 0.5038 | 0.4777–0.5299 | 87.83 | 84.89–89.7 | 7 | 6 | 5634 | 4095 | 2195 | 1539 | 614.9 | 0.1089 | 0.3213 | 2146.0 | 1578.0 | 8634000.0 | 80.55 |
| Claude Code | 2.1.300 | _all | 0.5137 | 0.488–0.5393 | 86.07 | 83.17–87.97 | 7 | 15 | 5654 | 4095 | 2233 | 1559 | 775.1 | 0.1263 | 0.3706 | 2215.0 | 1913.0 | 10780000.0 | 81.97 |
| Codex | 0.162.1 | _all | 0.4853 | 0.4598–0.5108 | 84.39 | 81.44–86.51 | 14 | 15 | 5122 | 4095 | 2047 | 1027 | 575.1 | 0.1141 | 0.343 | 1701.0 | 1349.0 | 10600000.0 | 95.15 |
| oh-my-pi | 18.18.3 | high | 0.5903 | 0.5512–0.6294 | 84.54 | 80.95–87.65 | 19 | 18 | 1841 | 1755 | 1030 | 86 | 188.9 | 0.1039 | 0.178 | 1316.0 | 1123.0 | 7891000.0 | 72.48 |
| Pi | 1.2.0 | high | 0.6235 | 0.5855–0.6615 | 95.07 | 92.19–97.36 | 6 | 1 | 2243 | 1755 | 1082 | 488 | 199.1 | 0.07946 | 0.1238 | 1243.0 | 673.1 | 5220000.0 | 64.81 |
| Claude Code | 2.1.300 | high | 0.6451 | 0.6072–0.683 | 89.0 | 85.78–91.79 | 1 | 10 | 2079 | 1755 | 1124 | 324 | 249.6 | 0.11 | 0.1735 | 1521.0 | 1190.0 | 7888000.0 | 68.59 |
| Codex | 0.162.1 | high | 0.5928 | 0.5553–0.6304 | 88.21 | 84.18–91.97 | 19 | 10 | 2006 | 1755 | 1019 | 251 | 179.2 | 0.09048 | 0.1686 | 972.7 | 621.4 | 7993000.0 | 82.31 |
| oh-my-pi | 18.18.3 | low | 0.577 | 0.5294–0.6246 | 84.07 | 80.11–87.47 | 18 | 22 | 1235 | 1170 | 666 | 65 | 106.5 | 0.08671 | 0.1563 | 820.7 | 631.0 | 4497000.0 | 65.76 |
| Pi | 1.2.0 | low | 0.6234 | 0.5767–0.6701 | 95.56 | 92.12–98.13 | 9 | 1 | 1538 | 1170 | 721 | 368 | 112.2 | 0.06758 | 0.1125 | 1088.0 | 552.2 | 3835000.0 | 57.57 |
| Claude Code | 2.1.300 | low | 0.6429 | 0.5964–0.6893 | 89.55 | 85.71–92.56 | 1 | 7 | 1396 | 1170 | 746 | 226 | 131.6 | 0.09238 | 0.1483 | 1040.0 | 700.8 | 4513000.0 | 59.24 |
| Codex | 0.162.1 | low | 0.5611 | 0.5157–0.6065 | 79.7 | 75.75–83.37 | 18 | 24 | 1401 | 1170 | 641 | 231 | 129.6 | 0.09798 | 0.2111 | 919.9 | 545.3 | 5377000.0 | 74.74 |

Raw `_all/_all` JSON (minified prefix, live `/api/index`):

> `oh-my-pi {"cost_per_trial":0.1158,"cost_per_pass":0.3362,"tokens_per_trial":13330000.0,"calls_per_trial":105.3,"model_s_per_trial":1378.0,"agent_s_per_trial":1581.0,"rerun_flip":0.2464,"pass_all3":0.2933,"pass_mean3":0.4829,"pass_any3":0.663,"n_trials":4564,"n_scored":4095,"n_pass":2072,"n_infra":469,"cost_usd":507.4,"n_tasks3":1365,"macro":0.4829,"ci":[0.4567,0.509],"pass_all3_ci":[0.2692,0.3175],…`
> `pi {"cost_per_trial":0.1089,"cost_per_pass":0.3213,"tokens_per_trial":8634000.0,"calls_per_trial":80.55,"model_s_per_trial":1578.0,"agent_s_per_trial":2146.0,"rerun_flip":0.2337,"pass_all3":0.3265,"pass_mean3":0.5038,"pass_any3":0.677,"n_trials":5634,"n_scored":4095,"n_pass":2195,"n_infra":1539,"cost_usd":614.9,"n_tasks3":1365,"macro":0.5038,"ci":[0.4777,0.5299],…`
> `claude-code {"cost_per_trial":0.1263,"cost_per_pass":0.3706,"tokens_per_trial":10780000.0,"calls_per_trial":81.97,"model_s_per_trial":1913.0,"agent_s_per_trial":2215.0,"rerun_flip":0.2283,"pass_all3":0.3373,"pass_mean3":0.5137,"pass_any3":0.6798,"n_trials":5654,"n_scored":4095,"n_pass":2233,"n_infra":1559,"cost_usd":775.1,"n_tasks3":1365,"macro":0.5137,"ci":[0.488,0.5393],…`
> `codex {"cost_per_trial":0.1141,"cost_per_pass":0.343,"tokens_per_trial":10600000.0,"calls_per_trial":95.15,"model_s_per_trial":1349.0,"agent_s_per_trial":1701.0,"rerun_flip":0.2413,"pass_all3":0.3019,"pass_mean3":0.4853,"pass_any3":0.6638,"n_trials":5122,"n_scored":4095,"n_pass":2047,"n_infra":1027,"cost_usd":575.1,"n_tasks3":1365,"macro":0.4853,"ci":[0.4598,0.5108],…`

Per-benchmark `_all` cells (payload node `_all/_all`; `rate` CI is the benchmark CI):

| Harness | Benchmark | rate | 95% CI | tasks | n_trials | n_scored | n_pass | n_infra | cost_usd | cost/trial | agent_s/trial | model_s/trial |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| oh-my-pi | deep-swe | 0.4182 | 0.3848–0.4516 | 756/756 | 2325 | 2268 | 1022 | 57 | 441.2 | 0.1885 | 2265.0 | 2027.0 |
| oh-my-pi | terminal-bench-2.1 | 0.5475 | 0.5074–0.5876 | 609/609 | 2239 | 1827 | 1050 | 412 | 66.13 | 0.02563 | 731.8 | 571.9 |
| Pi | deep-swe | 0.4207 | 0.387–0.4544 | 756/756 | 3332 | 2268 | 1061 | 1064 | 559.5 | 0.1807 | 3219.0 | 2459.0 |
| Pi | terminal-bench-2.1 | 0.587 | 0.5472–0.6267 | 609/609 | 2302 | 1827 | 1134 | 475 | 55.4 | 0.01967 | 812.9 | 484.5 |
| Claude Code | deep-swe | 0.4377 | 0.4054–0.4699 | 756/756 | 3152 | 2268 | 1096 | 884 | 695.9 | 0.2061 | 3286.0 | 2947.0 |
| Claude Code | terminal-bench-2.1 | 0.5897 | 0.5499–0.6294 | 609/609 | 2502 | 1827 | 1137 | 675 | 79.16 | 0.0272 | 885.4 | 629.6 |
| Codex | deep-swe | 0.3568 | 0.3248–0.3888 | 756/756 | 2506 | 2268 | 881 | 238 | 486.0 | 0.1826 | 2518.0 | 2084.0 |
| Codex | terminal-bench-2.1 | 0.6138 | 0.5743–0.6533 | 609/609 | 2616 | 1827 | 1166 | 789 | 89.13 | 0.02911 | 685.5 | 437.0 |

## 5. Per-model setup rows (macro = mean of the two benchmark rates)

Stage `full` throughout. `macro`/`ci`/`overall`/`overall_ci`/`rank`/`overall_rank` from
`/api/index` node `leaderboard[model].stages.full.efforts[effort].harnesses[h]`;
`setup_score/setup_ci/setup_rank` in `cells.csv` agree (0 mismatches, §2).
Date for every row: payload `generated_at` **2026-12-22T14:05:37Z**, release **v0.1.20**
(bucket `index/public.json` `2026-12-22T11:59:46Z`, same values). Benchmarks per setup:
`deep-swe` (108 tasks) + `terminal-bench-2.1` (87 tasks) — split in §6.

| Harness | Model | Effort | macro | macro 95% CI | Overall | Overall CI | rank | overall_rank | n_trials | n_scored | n_pass | n_infra | cost_usd | cost/trial | cost/pass | agent_s/trial | model_s/trial | version |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| oh-my-pi | zai-org/GLM-5.3-Flash | high | 0.5774 | 0.5091–0.6458 | 82.21 | 76.93–86.11 | 20 | 20 | 631 | 585 | 337 | 46 | 112.6 | 0.1848 | 0.3208 | 1625.0 | 1424.0 | 18.18.3 |
| pi | zai-org/GLM-5.3-Flash | high | 0.6507 | 0.5852–0.7162 | 94.65 | 89.46–98.13 | 5 | 1 | 728 | 585 | 377 | 143 | 118.0 | 0.153 | 0.2374 | 1465.0 | 891.5 | 1.2.0 |
| claude-code | zai-org/GLM-5.3-Flash | high | 0.615 | 0.5479–0.6821 | 86.55 | 81.19–90.62 | 5 | 11 | 700 | 585 | 357 | 115 | 136.9 | 0.1804 | 0.2957 | 1763.0 | 1457.0 | 2.1.300 |
| codex | zai-org/GLM-5.3-Flash | high | 0.5062 | 0.4404–0.5719 | 78.48 | 72.36–83.27 | 25 | 20 | 767 | 585 | 286 | 182 | 109.6 | 0.1629 | 0.3331 | 1151.0 | 652.7 | 0.162.1 |
| oh-my-pi | zai-org/GLM-5.3-Flash | low | 0.5463 | 0.479–0.6137 | 82.95 | 77.22–87.36 | 13 | 11 | 619 | 585 | 313 | 34 | 73.33 | 0.1185 | 0.2216 | 921.2 | 727.5 | 18.18.3 |
| pi | zai-org/GLM-5.3-Flash | low | 0.5711 | 0.5032–0.6389 | 94.82 | 89.05–98.53 | 1 | 1 | 663 | 585 | 330 | 78 | 58.54 | 0.08274 | 0.1467 | 1065.0 | 569.8 | 1.2.0 |
| claude-code | zai-org/GLM-5.3-Flash | low | 0.5923 | 0.5247–0.6598 | 89.36 | 83.49–93.06 | 1 | 1 | 654 | 585 | 343 | 69 | 74.25 | 0.1121 | 0.1912 | 1122.0 | 747.7 | 2.1.300 |
| codex | zai-org/GLM-5.3-Flash | low | 0.4339 | 0.3689–0.4989 | 66.59 | 60.61–71.63 | 25 | 25 | 774 | 585 | 243 | 189 | 95.98 | 0.1431 | 0.3444 | 1047.0 | 552.7 | 0.162.1 |
| oh-my-pi | deepseek-ai/DeepSeek-V4.1-Flash | high | 0.6172 | 0.5506–0.6839 | 82.68 | 78.09–86.52 | 21 | 25 | 623 | 585 | 357 | 38 | 47.01 | 0.07681 | 0.1259 | 927.1 | 725.1 | 18.18.3 |
| pi | deepseek-ai/DeepSeek-V4.1-Flash | high | 0.6838 | 0.6196–0.748 | 92.99 | 88.64–96.34 | 9 | 1 | 929 | 585 | 397 | 344 | 69.74 | 0.06592 | 0.09713 | 1233.0 | 605.0 | 1.2.0 |
| claude-code | deepseek-ai/DeepSeek-V4.1-Flash | high | 0.7018 | 0.6391–0.7644 | 85.7 | 81.49–88.9 | 1 | 18 | 794 | 585 | 406 | 209 | 81.86 | 0.09673 | 0.1394 | 1105.0 | 752.6 | 2.1.300 |
| codex | deepseek-ai/DeepSeek-V4.1-Flash | high | 0.7053 | 0.6425–0.7681 | 96.8 | 92.55–99.61 | 1 | 1 | 652 | 585 | 409 | 67 | 42.29 | 0.06202 | 0.08871 | 859.8 | 583.3 | 0.162.1 |
| oh-my-pi | deepseek-ai/DeepSeek-V4.1-Flash | low | 0.6077 | 0.5404–0.6751 | 85.8 | 80.48–88.88 | 23 | 20 | 616 | 585 | 353 | 31 | 33.16 | 0.05488 | 0.09095 | 720.1 | 534.5 | 18.18.3 |
| pi | deepseek-ai/DeepSeek-V4.1-Flash | low | 0.6757 | 0.6115–0.7398 | 93.68 | 88.81–96.19 | 1 | 1 | 875 | 585 | 391 | 290 | 53.62 | 0.05242 | 0.07843 | 1110.0 | 534.6 | 1.2.0 |
| claude-code | deepseek-ai/DeepSeek-V4.1-Flash | low | 0.6934 | 0.6297–0.7572 | 87.71 | 82.83–90.4 | 1 | 20 | 742 | 585 | 403 | 157 | 57.34 | 0.07268 | 0.1055 | 958.6 | 654.0 | 2.1.300 |
| codex | deepseek-ai/DeepSeek-V4.1-Flash | low | 0.6883 | 0.625–0.7517 | 94.68 | 90.2–97.06 | 1 | 1 | 627 | 585 | 398 | 42 | 33.58 | 0.05288 | 0.07773 | 792.5 | 537.9 | 0.162.1 |
| oh-my-pi | RecursiveSI/flint | default | 0.2198 | 0.1633–0.2764 | 59.01 | 49.69–66.71 | 9 | 9 | 878 | 585 | 120 | 293 | 138.2 | 0.194 | 0.9458 | 2107.0 | 1838.0 | 18.18.3 |
| pi | RecursiveSI/flint | default | 0.2548 | 0.1958–0.3138 | 65.71 | 57.18–71.78 | 9 | 9 | 1264 | 585 | 140 | 679 | 250.4 | 0.2598 | 1.085 | 4558.0 | 4014.0 | 1.2.0 |
| claude-code | RecursiveSI/flint | default | 0.2335 | 0.1778–0.2892 | 60.9 | 52.54–66.6 | 9 | 9 | 1387 | 585 | 125 | 802 | 309.3 | 0.246 | 1.151 | 4378.0 | 4157.0 | 2.1.300 |
| codex | RecursiveSI/flint | default | 0.2499 | 0.1944–0.3054 | 65.14 | 55.67–72.33 | 9 | 9 | 1125 | 585 | 133 | 540 | 214.9 | 0.2321 | 1.021 | 3244.0 | 2923.0 | 0.162.1 |
| oh-my-pi | thinkingmachines/Inkling-2-Mini | max | 0.4439 | 0.3755–0.5123 | 69.35 | 62.45–73.57 | 1 | 11 | 610 | 585 | 256 | 25 | 73.75 | 0.1173 | 0.2681 | 2305.0 | 2125.0 | 18.18.3 |
| pi | thinkingmachines/Inkling-2-Mini | max | 0.4377 | 0.3695–0.5059 | 70.13 | 63.6–73.99 | 11 | 11 | 589 | 585 | 252 | 4 | 53.26 | 0.08803 | 0.2043 | 2703.0 | 2052.0 | 1.2.0 |
| claude-code | thinkingmachines/Inkling-2-Mini | max | 0.415 | 0.3473–0.4826 | 65.93 | 59.17–70.42 | 11 | 11 | 792 | 585 | 238 | 207 | 84.58 | 0.1018 | 0.2503 | 2529.0 | 2241.0 | 2.1.300 |
| codex | thinkingmachines/Inkling-2-Mini | max | 0.4426 | 0.3746–0.5107 | 71.38 | 64.68–75.33 | 1 | 1 | 590 | 585 | 254 | 5 | 51.45 | 0.08158 | 0.1879 | 2426.0 | 2031.0 | 0.162.1 |
| oh-my-pi | Qwen/Qwen4-35B-A3B-FP8 | high | 0.5763 | 0.5079–0.6446 | 76.84 | 70.86–80.5 | 1 | 13 | 587 | 585 | 336 | 2 | 29.37 | 0.0502 | 0.08741 | 1397.0 | 1221.0 | 18.18.3 |
| pi | Qwen/Qwen4-35B-A3B-FP8 | high | 0.536 | 0.4681–0.6039 | 90.66 | 85.04–93.83 | 19 | 1 | 586 | 585 | 308 | 1 | 11.38 | 0.01945 | 0.03694 | 1030.0 | 522.8 | 1.2.0 |
| claude-code | Qwen/Qwen4-35B-A3B-FP8 | high | 0.6186 | 0.5513–0.6858 | 81.07 | 75.69–81.77 | 1 | 13 | 585 | 585 | 361 | 0 | 30.84 | 0.05272 | 0.08543 | 1694.0 | 1361.0 | 2.1.300 |
| codex | Qwen/Qwen4-35B-A3B-FP8 | high | 0.567 | 0.5006–0.6335 | 76.7 | 69.77–81.07 | 1 | 13 | 587 | 585 | 324 | 2 | 27.3 | 0.04658 | 0.0841 | 907.7 | 628.3 | 0.162.1 |
| oh-my-pi | ricursiveAI/Ripple-65B-Preview | default | 0.438 | 0.3701–0.5059 | 66.74 | 60.85–70.41 | 13 | 21 | 1143 | 585 | 251 | 558 | 1709.0 | 2.563 | 5.974 | 2665.0 | 2551.0 | 18.18.3 |
| pi | ricursiveAI/Ripple-65B-Preview | default | 0.5356 | 0.468–0.6032 | 85.7 | 79.42–88.44 | 1 | 1 | 1056 | 585 | 307 | 471 | 1507.0 | 1.634 | 3.114 | 2276.0 | 1603.0 | 1.2.0 |
| claude-code | ricursiveAI/Ripple-65B-Preview | default | 0.4638 | 0.3956–0.5319 | 73.28 | 66.71–77.03 | 13 | 16 | 1107 | 585 | 266 | 522 | 2318.0 | 2.003 | 4.405 | 2289.0 | 1844.0 | 2.1.300 |
| codex | ricursiveAI/Ripple-65B-Preview | default | 0.5583 | 0.4908–0.6259 | 89.6 | 83.58–91.01 | 1 | 1 | 823 | 585 | 321 | 238 | 1555.0 | 1.547 | 2.819 | 1744.0 | 1299.0 | 0.162.1 |

Per-model order (payload macros): oh-my-pi is **above** Pi on Qwen4-35B-A3B (`0.5763` vs `0.536`) and slightly above on Inkling-2-Mini (`0.4439` vs `0.4377`), and **below** Pi on GLM-5.3-Flash, DeepSeek-V4.1-Flash and Flint (see table). Reading note (no inference): on GLM-5.3-Flash Codex is last on macro at both efforts
(`rank 25`), while on DeepSeek-V4.1-Flash all four tie at `rank 1` at low
(oh-my-pi `rank 23` is the exception) — see raw `rank` values above. On Qwen4 Pi has the
worst macro of the four (`0.536`, `rank 19`) but `overall_rank 1` (cheapest: cost/trial 0.01945).

## 6. Per-benchmark cells (rate per benchmark)

`rate`/`ci` from the cell node `[model][effort][harness].benchmarks[bench]`; identical in
`cells.csv` (`rate,ci_low,ci_high,…,setup_score,…`). `tasks` = `n_tasks/n_tasks_expected`.

| Harness | Model | Effort | Benchmark | rate | 95% CI | tasks | n_trials | n_scored | n_pass | n_infra | cost_usd | cost/trial | agent_s/trial | model_s/trial | version |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| oh-my-pi | zai-org/GLM-5.3-Flash | high | deep-swe | 0.5648 | 0.4707–0.6545 | 108/108 | 330 | 324 | 183 | 6 | 99.54 | 0.3033 | 2301.0 | 2098.0 | 18.18.3 |
| oh-my-pi | zai-org/GLM-5.3-Flash | high | terminal-bench-2.1 | 0.59 | 0.485–0.6874 | 87/87 | 301 | 261 | 154 | 40 | 13.01 | 0.0377 | 785.4 | 587.8 | 18.18.3 |
| pi | zai-org/GLM-5.3-Flash | high | deep-swe | 0.5926 | 0.4983–0.6805 | 108/108 | 418 | 324 | 192 | 94 | 107.6 | 0.2534 | 2088.0 | 1270.0 | 1.2.0 |
| pi | zai-org/GLM-5.3-Flash | high | terminal-bench-2.1 | 0.7088 | 0.6061–0.7938 | 87/87 | 310 | 261 | 185 | 49 | 10.39 | 0.02845 | 690.6 | 421.0 | 1.2.0 |
| claude-code | zai-org/GLM-5.3-Flash | high | deep-swe | 0.571 | 0.4768–0.6603 | 108/108 | 388 | 324 | 185 | 64 | 120.4 | 0.2889 | 2562.0 | 2198.0 | 2.1.300 |
| claude-code | zai-org/GLM-5.3-Flash | high | terminal-bench-2.1 | 0.659 | 0.5546–0.75 | 87/87 | 312 | 261 | 172 | 51 | 16.49 | 0.04576 | 769.6 | 536.4 | 2.1.300 |
| codex | zai-org/GLM-5.3-Flash | high | deep-swe | 0.3457 | 0.2627–0.4393 | 108/108 | 348 | 324 | 112 | 24 | 83.8 | 0.2431 | 1544.0 | 861.2 | 0.162.1 |
| codex | zai-org/GLM-5.3-Flash | high | terminal-bench-2.1 | 0.6667 | 0.5624–0.7568 | 87/87 | 419 | 261 | 174 | 158 | 25.8 | 0.06329 | 662.8 | 393.9 | 0.162.1 |
| oh-my-pi | zai-org/GLM-5.3-Flash | low | deep-swe | 0.4414 | 0.3513–0.5354 | 108/108 | 334 | 324 | 143 | 10 | 59.77 | 0.1822 | 1215.0 | 1007.0 | 18.18.3 |
| oh-my-pi | zai-org/GLM-5.3-Flash | low | terminal-bench-2.1 | 0.6513 | 0.5467–0.7431 | 87/87 | 285 | 261 | 170 | 24 | 13.56 | 0.03948 | 556.5 | 381.2 | 18.18.3 |
| pi | zai-org/GLM-5.3-Flash | low | deep-swe | 0.5062 | 0.4133–0.5986 | 108/108 | 366 | 324 | 164 | 42 | 48.82 | 0.1292 | 1438.0 | 791.4 | 1.2.0 |
| pi | zai-org/GLM-5.3-Flash | low | terminal-bench-2.1 | 0.636 | 0.5312–0.7294 | 87/87 | 297 | 261 | 166 | 36 | 9.719 | 0.02506 | 601.7 | 294.8 | 1.2.0 |
| claude-code | zai-org/GLM-5.3-Flash | low | deep-swe | 0.537 | 0.4433–0.6282 | 108/108 | 354 | 324 | 174 | 30 | 62.08 | 0.1725 | 1501.0 | 1049.0 | 2.1.300 |
| claude-code | zai-org/GLM-5.3-Flash | low | terminal-bench-2.1 | 0.6475 | 0.5428–0.7397 | 87/87 | 300 | 261 | 169 | 39 | 12.17 | 0.03716 | 652.7 | 373.4 | 2.1.300 |
| codex | zai-org/GLM-5.3-Flash | low | deep-swe | 0.2623 | 0.1886–0.3524 | 108/108 | 346 | 324 | 85 | 22 | 72.46 | 0.2123 | 1420.0 | 725.2 | 0.162.1 |
| codex | zai-org/GLM-5.3-Flash | low | terminal-bench-2.1 | 0.6054 | 0.5003–0.7015 | 87/87 | 428 | 261 | 158 | 167 | 23.52 | 0.05714 | 584.5 | 338.5 | 0.162.1 |
| oh-my-pi | deepseek-ai/DeepSeek-V4.1-Flash | high | deep-swe | 0.5525 | 0.4585–0.6428 | 108/108 | 335 | 324 | 179 | 11 | 35.14 | 0.1064 | 1225.0 | 998.1 | 18.18.3 |
| oh-my-pi | deepseek-ai/DeepSeek-V4.1-Flash | high | terminal-bench-2.1 | 0.682 | 0.5782–0.7704 | 87/87 | 288 | 261 | 178 | 27 | 11.88 | 0.04008 | 556.7 | 386.2 | 18.18.3 |
| pi | deepseek-ai/DeepSeek-V4.1-Flash | high | deep-swe | 0.6358 | 0.5418–0.7204 | 108/108 | 620 | 324 | 206 | 296 | 61.78 | 0.1022 | 1753.0 | 850.6 | 1.2.0 |
| pi | deepseek-ai/DeepSeek-V4.1-Flash | high | terminal-bench-2.1 | 0.7318 | 0.6304–0.8136 | 87/87 | 309 | 261 | 191 | 48 | 7.961 | 0.02084 | 587.2 | 300.2 | 1.2.0 |
| claude-code | deepseek-ai/DeepSeek-V4.1-Flash | high | deep-swe | 0.6296 | 0.5356–0.7148 | 108/108 | 460 | 324 | 204 | 136 | 68.83 | 0.1487 | 1399.0 | 1009.0 | 2.1.300 |
| claude-code | deepseek-ai/DeepSeek-V4.1-Flash | high | terminal-bench-2.1 | 0.7739 | 0.6756–0.8492 | 87/87 | 334 | 261 | 202 | 73 | 13.03 | 0.03222 | 740.9 | 434.2 | 2.1.300 |
| codex | deepseek-ai/DeepSeek-V4.1-Flash | high | deep-swe | 0.6481 | 0.5544–0.7317 | 108/108 | 361 | 324 | 210 | 37 | 34.62 | 0.09198 | 1128.0 | 821.6 | 0.162.1 |
| codex | deepseek-ai/DeepSeek-V4.1-Flash | high | terminal-bench-2.1 | 0.7625 | 0.6631–0.8396 | 87/87 | 291 | 261 | 199 | 30 | 7.669 | 0.02483 | 527.0 | 287.4 | 0.162.1 |
| oh-my-pi | deepseek-ai/DeepSeek-V4.1-Flash | low | deep-swe | 0.5679 | 0.4737–0.6574 | 108/108 | 329 | 324 | 184 | 5 | 26.4 | 0.081 | 984.9 | 779.9 | 18.18.3 |
| oh-my-pi | deepseek-ai/DeepSeek-V4.1-Flash | low | terminal-bench-2.1 | 0.6475 | 0.5428–0.7397 | 87/87 | 287 | 261 | 169 | 26 | 6.764 | 0.02246 | 391.5 | 230.0 | 18.18.3 |
| pi | deepseek-ai/DeepSeek-V4.1-Flash | low | deep-swe | 0.608 | 0.5138–0.6949 | 108/108 | 571 | 324 | 197 | 247 | 47.16 | 0.08088 | 1538.0 | 744.6 | 1.2.0 |
| pi | deepseek-ai/DeepSeek-V4.1-Flash | low | terminal-bench-2.1 | 0.7433 | 0.6426–0.8234 | 87/87 | 304 | 261 | 194 | 43 | 6.463 | 0.01709 | 579.4 | 273.8 | 1.2.0 |
| claude-code | deepseek-ai/DeepSeek-V4.1-Flash | low | deep-swe | 0.6512 | 0.5576–0.7345 | 108/108 | 422 | 324 | 211 | 98 | 48.19 | 0.1127 | 1244.0 | 912.8 | 2.1.300 |
| claude-code | deepseek-ai/DeepSeek-V4.1-Flash | low | terminal-bench-2.1 | 0.7356 | 0.6344–0.8169 | 87/87 | 320 | 261 | 192 | 59 | 9.149 | 0.02304 | 604.3 | 332.7 | 2.1.300 |
| codex | deepseek-ai/DeepSeek-V4.1-Flash | low | deep-swe | 0.6142 | 0.52–0.7006 | 108/108 | 344 | 324 | 199 | 20 | 27.68 | 0.07947 | 1032.0 | 768.4 | 0.162.1 |
| codex | deepseek-ai/DeepSeek-V4.1-Flash | low | terminal-bench-2.1 | 0.7625 | 0.6631–0.8396 | 87/87 | 283 | 261 | 199 | 22 | 5.9 | 0.01988 | 495.0 | 251.8 | 0.162.1 |
| oh-my-pi | RecursiveSI/flint | default | deep-swe | 0.08333 | 0.04446–0.1508 | 108/108 | 344 | 324 | 27 | 20 | 124.3 | 0.3248 | 3115.0 | 2751.0 | 18.18.3 |
| oh-my-pi | RecursiveSI/flint | default | terminal-bench-2.1 | 0.3563 | 0.2637–0.4611 | 87/87 | 534 | 261 | 93 | 273 | 13.95 | 0.03162 | 855.4 | 704.0 | 18.18.3 |
| pi | RecursiveSI/flint | default | deep-swe | 0.1111 | 0.06471–0.1842 | 108/108 | 706 | 324 | 36 | 382 | 235.6 | 0.4447 | 7355.0 | 6647.0 | 1.2.0 |
| pi | RecursiveSI/flint | default | terminal-bench-2.1 | 0.3985 | 0.302–0.5035 | 87/87 | 558 | 261 | 104 | 297 | 14.85 | 0.03015 | 1086.0 | 746.9 | 1.2.0 |
| claude-code | RecursiveSI/flint | default | deep-swe | 0.04938 | 0.02183–0.1079 | 108/108 | 723 | 324 | 16 | 399 | 289.7 | 0.4152 | 7079.0 | 6880.0 | 2.1.300 |
| claude-code | RecursiveSI/flint | default | terminal-bench-2.1 | 0.4176 | 0.3196–0.5226 | 87/87 | 664 | 261 | 109 | 403 | 19.55 | 0.03599 | 1025.0 | 777.3 | 2.1.300 |
| codex | RecursiveSI/flint | default | deep-swe | 0.04012 | 0.01627–0.09557 | 108/108 | 453 | 324 | 13 | 129 | 195.8 | 0.3903 | 5255.0 | 4874.0 | 0.162.1 |
| codex | RecursiveSI/flint | default | terminal-bench-2.1 | 0.4598 | 0.359–0.564 | 87/87 | 672 | 261 | 120 | 411 | 19.06 | 0.03561 | 747.5 | 501.1 | 0.162.1 |
| oh-my-pi | thinkingmachines/Inkling-2-Mini | max | deep-swe | 0.3858 | 0.2994–0.48 | 108/108 | 328 | 324 | 125 | 4 | 69.66 | 0.1992 | 3442.0 | 3239.0 | 18.18.3 |
| oh-my-pi | thinkingmachines/Inkling-2-Mini | max | terminal-bench-2.1 | 0.5019 | 0.399–0.6047 | 87/87 | 282 | 261 | 131 | 21 | 4.088 | 0.01563 | 894.9 | 742.2 | 18.18.3 |
| pi | thinkingmachines/Inkling-2-Mini | max | deep-swe | 0.3735 | 0.288–0.4676 | 108/108 | 326 | 324 | 121 | 2 | 49.08 | 0.1465 | 4004.0 | 3140.0 | 1.2.0 |
| pi | thinkingmachines/Inkling-2-Mini | max | terminal-bench-2.1 | 0.5019 | 0.399–0.6047 | 87/87 | 263 | 261 | 131 | 2 | 4.186 | 0.01549 | 1089.0 | 701.2 | 1.2.0 |
| claude-code | thinkingmachines/Inkling-2-Mini | max | deep-swe | 0.3395 | 0.2571–0.433 | 108/108 | 481 | 324 | 110 | 157 | 79.12 | 0.1691 | 3670.0 | 3380.0 | 2.1.300 |
| claude-code | thinkingmachines/Inkling-2-Mini | max | terminal-bench-2.1 | 0.4904 | 0.388–0.5936 | 87/87 | 311 | 261 | 128 | 50 | 5.469 | 0.01828 | 1112.0 | 828.0 | 2.1.300 |
| codex | thinkingmachines/Inkling-2-Mini | max | deep-swe | 0.3642 | 0.2796–0.4582 | 108/108 | 328 | 324 | 118 | 4 | 47.41 | 0.1349 | 3564.0 | 3087.0 | 0.162.1 |
| codex | thinkingmachines/Inkling-2-Mini | max | terminal-bench-2.1 | 0.5211 | 0.4174–0.6229 | 87/87 | 262 | 261 | 136 | 1 | 4.046 | 0.01537 | 1013.0 | 720.5 | 0.162.1 |
| oh-my-pi | Qwen/Qwen4-35B-A3B-FP8 | high | deep-swe | 0.5586 | 0.4646–0.6487 | 108/108 | 325 | 324 | 181 | 1 | 26.49 | 0.08175 | 1907.0 | 1705.0 | 18.18.3 |
| oh-my-pi | Qwen/Qwen4-35B-A3B-FP8 | high | terminal-bench-2.1 | 0.5939 | 0.4888–0.691 | 87/87 | 262 | 261 | 155 | 1 | 2.882 | 0.01104 | 763.7 | 620.5 | 18.18.3 |
| pi | Qwen/Qwen4-35B-A3B-FP8 | high | deep-swe | 0.4475 | 0.3572–0.5415 | 108/108 | 325 | 324 | 145 | 1 | 9.55 | 0.02947 | 1328.0 | 678.4 | 1.2.0 |
| pi | Qwen/Qwen4-35B-A3B-FP8 | high | terminal-bench-2.1 | 0.6245 | 0.5195–0.719 | 87/87 | 261 | 261 | 163 | 0 | 1.829 | 0.007007 | 660.4 | 329.8 | 1.2.0 |
| claude-code | Qwen/Qwen4-35B-A3B-FP8 | high | deep-swe | 0.6049 | 0.5107–0.692 | 108/108 | 324 | 324 | 196 | 0 | 27.54 | 0.085 | 2329.0 | 1890.0 | 2.1.300 |
| claude-code | Qwen/Qwen4-35B-A3B-FP8 | high | terminal-bench-2.1 | 0.6322 | 0.5273–0.7259 | 87/87 | 261 | 261 | 165 | 0 | 3.297 | 0.01263 | 905.7 | 704.4 | 2.1.300 |
| codex | Qwen/Qwen4-35B-A3B-FP8 | high | deep-swe | 0.4444 | 0.3542–0.5385 | 108/108 | 326 | 324 | 144 | 2 | 24.17 | 0.07444 | 1210.0 | 870.4 | 0.162.1 |
| codex | Qwen/Qwen4-35B-A3B-FP8 | high | terminal-bench-2.1 | 0.6897 | 0.5862–0.7771 | 87/87 | 261 | 261 | 180 | 0 | 3.13 | 0.01199 | 532.0 | 327.8 | 0.162.1 |
| oh-my-pi | ricursiveAI/Ripple-65B-Preview | default | deep-swe | 0.3549 | 0.2711–0.4487 | 108/108 | 574 | 324 | 115 | 250 | 1562.0 | 4.281 | 4055.0 | 4025.0 | 18.18.3 |
| oh-my-pi | ricursiveAI/Ripple-65B-Preview | default | terminal-bench-2.1 | 0.5211 | 0.4174–0.6229 | 87/87 | 569 | 261 | 136 | 308 | 147.3 | 0.4306 | 940.5 | 720.1 | 18.18.3 |
| pi | ricursiveAI/Ripple-65B-Preview | default | deep-swe | 0.4352 | 0.3455–0.5293 | 108/108 | 669 | 324 | 141 | 345 | 1387.0 | 2.716 | 3390.0 | 2504.0 | 1.2.0 |
| pi | ricursiveAI/Ripple-65B-Preview | default | terminal-bench-2.1 | 0.636 | 0.5312–0.7294 | 87/87 | 387 | 261 | 166 | 126 | 120.1 | 0.2915 | 893.0 | 483.5 | 1.2.0 |
| claude-code | ricursiveAI/Ripple-65B-Preview | default | deep-swe | 0.3796 | 0.2937–0.4738 | 108/108 | 690 | 324 | 123 | 366 | 2100.0 | 3.317 | 3384.0 | 2741.0 | 2.1.300 |
| claude-code | ricursiveAI/Ripple-65B-Preview | default | terminal-bench-2.1 | 0.5479 | 0.4435–0.6482 | 87/87 | 417 | 261 | 143 | 156 | 217.6 | 0.3723 | 930.0 | 730.4 | 2.1.300 |
| codex | ricursiveAI/Ripple-65B-Preview | default | deep-swe | 0.4691 | 0.3777–0.5627 | 108/108 | 463 | 324 | 152 | 139 | 1415.0 | 2.513 | 2497.0 | 1945.0 | 0.162.1 |
| codex | ricursiveAI/Ripple-65B-Preview | default | terminal-bench-2.1 | 0.6475 | 0.5428–0.7397 | 87/87 | 360 | 261 | 169 | 99 | 139.8 | 0.3484 | 807.8 | 498.7 | 0.162.1 |

| oh-my-pi | _all models (excl. Ripple) | _all | deep-swe | 0.4182 | 0.3848–0.4516 | 756/756 | 2325 | 2268 | 1022 | 57 | 441.2 | 0.1885 | 2265.0 | 2027.0 | 18.18.3 | macro=0.4829 CI 0.4567–0.509 overall=83.77 |
| oh-my-pi | _all models (excl. Ripple) | _all | terminal-bench-2.1 | 0.5475 | 0.5074–0.5876 | 609/609 | 2239 | 1827 | 1050 | 412 | 66.13 | 0.02563 | 731.8 | 571.9 | 18.18.3 | macro=0.4829 CI 0.4567–0.509 overall=83.77 |
| pi | _all models (excl. Ripple) | _all | deep-swe | 0.4207 | 0.387–0.4544 | 756/756 | 3332 | 2268 | 1061 | 1064 | 559.5 | 0.1807 | 3219.0 | 2459.0 | 1.2.0 | macro=0.5038 CI 0.4777–0.5299 overall=87.83 |
| pi | _all models (excl. Ripple) | _all | terminal-bench-2.1 | 0.587 | 0.5472–0.6267 | 609/609 | 2302 | 1827 | 1134 | 475 | 55.4 | 0.01967 | 812.9 | 484.5 | 1.2.0 | macro=0.5038 CI 0.4777–0.5299 overall=87.83 |
| claude-code | _all models (excl. Ripple) | _all | deep-swe | 0.4377 | 0.4054–0.4699 | 756/756 | 3152 | 2268 | 1096 | 884 | 695.9 | 0.2061 | 3286.0 | 2947.0 | 2.1.300 | macro=0.5137 CI 0.488–0.5393 overall=86.07 |
| claude-code | _all models (excl. Ripple) | _all | terminal-bench-2.1 | 0.5897 | 0.5499–0.6294 | 609/609 | 2502 | 1827 | 1137 | 675 | 79.16 | 0.0272 | 885.4 | 629.6 | 2.1.300 | macro=0.5137 CI 0.488–0.5393 overall=86.07 |
| codex | _all models (excl. Ripple) | _all | deep-swe | 0.3568 | 0.3248–0.3888 | 756/756 | 2506 | 2268 | 881 | 238 | 486.0 | 0.1826 | 2518.0 | 2084.0 | 0.162.1 | macro=0.4853 CI 0.4598–0.5108 overall=84.39 |
| codex | _all models (excl. Ripple) | _all | terminal-bench-2.1 | 0.6138 | 0.5743–0.6533 | 609/609 | 2616 | 1827 | 1166 | 789 | 89.13 | 0.02911 | 685.5 | 437.0 | 0.162.1 | macro=0.4853 CI 0.4598–0.5108 overall=84.39 |

(The last 8 rows are the `_all`-model aggregated cells from §4, repeated here so §6 is self-contained;
their `tasks` 756/609 are sums across the 5 non-deprecated models, not single-benchmark task counts.)

## 7. Built-in browser capture cross-check (`captures/harness-leaderboard.txt`)

Capture header quotes the redirect correctly (see §2). Default view = All-models `_all`. **Layout warning:** in this capture each value sits ABOVE its harness name (`83.8 / =15 / oh-my-pi`); reading downward would misassign Reasonix's 78.6 to oh-my-pi. All values below were matched by harness name, not position. Lookalikes excluded throughout: `oppi` = Hugging Face Pi plugin (leader in capture, not Pi/OMP); `ompi`/`ompi-gate` = HF unreleased OMP variants; `oh-my-hermes` unrelated. None is oh-my-pi.
Quoted capture lines (verbatim):

> `Performance` … `51.4` / `=7` / `Claude Code` … `50.4` / `=7` / `Pi` … `48.5` / `=14` / `Codex` … `48.3` / `=14` / `oh-my-pi`
> `=7 Claude Code v2.1.300 51.4% 48.8%–53.9% 61.9% 23.4% 69.8% 41.5% 60.4% 59.0% 43.8% $0.13 $0.37 / solve 36.9 min model 31.9 min`
> `=7 Pi v1.2.0 50.4% 47.8%–53.0% 53.6% 25.5% 68.0% 43.8% 61.1% 58.7% 42.1% $0.11 $0.32 / solve 35.8 min model 26.3 min`
> `=14 Codex v0.162.1 48.5% 46.0%–51.1% 56.7% 25.0% 69.7% 44.3% 47.0% 61.4% 35.7% $0.11 $0.34 / solve 28.4 min model 22.5 min`
> `=14 oh-my-pi v18.18.3 48.3% 45.7%–50.9% 57.6% 22.0% 61.3% 44.4% 56.2% 54.8% 41.8% $0.12 $0.34 / solve 26.4 min model 23.0 min`
> `Overall` … `87.8 =6 Pi` … `86.1 =15 Claude Code` … `84.4 =15 Codex` … `83.8 =15 oh-my-pi`
> `Cost` … `$0.11 Pi` … `$0.11 Codex` … `$0.12 oh-my-pi` … `$0.13 Claude Code`

Agreement: capture macros/CIs/cost-per-trial/Overall match the payload `_all/_all` values in §4
(e.g. Pi `50.4% 47.8%–53.0%` ↔ `macro 0.5038 ci [0.4777,0.5299]`; oh-my-pi `48.3% 45.7%–50.9%` ↔
`0.4829 [0.4567,0.509]`; Overall `87.8/86.1/84.4/83.8` ↔ `87.83/86.07/84.39/83.77`, rounding only).
Capture per-model columns (`Ranks by model`: oh-my-pi `56.2% GLM / 61.3% DS / 22.0% Flint / 44.4% Inkling / 57.6% Qwen4`;
Pi `61.1% / 68.0% / 25.5% / 43.8% / 53.6%`) are the model's `_all`-effort macros in §5 — verified, no conflict.
No numeric conflict found between capture and API/bucket. (Capture `TIME / TRIAL` shows rounded minutes,
e.g. Pi `35.8 min`; payload `agent_s_per_trial` 2146.0 s = 35.77 min — consistent rounding, quoted as-is in §4.)

## 8. LAB_NOTEBOOK.md — unreadable (exact errors) + what replaced it

Requested: fetch `LAB_NOTEBOOK.md` (~367 KB) and grep for `oh-my-pi`/`omp`/`ompi`/`Oh My Pi`.
**It does not exist in the public Space repo at `main`.** Exact errors (curl raw, 2026-12-22):

- `GET https://huggingface.co/spaces/harness-hub/harness-leaderboard/raw/main/LAB_NOTEBOOK.md`
  → **HTTP 404**, body `Entry not found` (15 bytes).
- `GET …/resolve/main/LAB_NOTEBOOK.md` → **HTTP 404**, body `Entry not found` (15 bytes).
- Same two URLs under `joelniklaus/harness-leaderboard` (→ redirect to `harness-hub/…`) → **HTTP 404** `Entry not found`.
- `GET https://huggingface.co/api/spaces/harness-hub/harness-leaderboard/tree/main/LAB_NOTEBOOK.md`
  → **HTTP 404** `{"error":"LAB_NOTEBOOK.md does not exist on \"main\""}` (54 bytes).
- Recursive tree `…/tree/main?recursive=true` (HTTP 200, 265 entries): **no** path containing
  `notebook` or `lab`; markdown files are only `CHANGELOG.md`, `README.md`,
  `docs/harness-settings.md`, `hlb/data/codex-unknown-model-prompt.md`, `space/static/logos/SOURCES.md`.
  Grep therefore impossible — nothing to grep. (No 60 s retry needed: deterministic 404s, not network/rate errors.)

Why: `CHANGELOG.md` raw (2026-12-08 entry):
> `Internal notes (the lab notebook, a spend report and an unpublished blog draft) moved to a private Hugging Face repository.`

So the notebook was **moved to a private HF repo** and is not publicly readable. No scores were
taken from it. (The brief's “~367 KB” size could not be verified from any public endpoint.)

Other unreadable / failed probes (exact):

- `GET https://huggingface.co/api/buckets/harness-hub/harness-leaderboard/files/index/public.json`
  → **HTTP 404** `{"error":"Sorry, we can't find the page you are looking for."}` (62 bytes).
  Same for `…/api/buckets/…/resolve/index/public.json` → HTTP 404 same body. (The working path is
  `/buckets/…/resolve/…` without `/api`, §2.)
- `GET https://huggingface.co/api/buckets/harness-hub/harness-leaderboard/tree/main?recursive=true`
  → HTTP 200 `[]` (2 bytes) — buckets have no `main` branch; tree without `main` works.

No network errors or rate limits were hit on the successful fetches (HF headers showed
`ratelimit: "api";r=492;t=51` etc., never exhausted).

OMP-adjacent public notes found instead (raw `CHANGELOG.md`, for context; these do **not** add numbers):
`oh-my-pi 18.18.3, Stencil Labs' open-source fork of Pi…` (2026-11-26 entry);
`New hidden harnesses ompi and ompi-gate (2026-12-15). oh-my-pi 18.18.3 … plus one omp extension (hlb/data/ompi.ts)…`
(hidden variants, **not** on the public board; registry `ranked` list ends `…, 'ompi', 'ompi-gate']`).
Hidden-harness trials are in the private staging bucket and do not appear in `/api/index` (public board only).

## 9. Raw source lines (audit appendix)

Benchmark definitions (payload `config.benchmarks`, `/api/index` raw):

> `{"terminal-bench-2.1": {"display": "Terminal-Bench 2.1", "short": "TB 2.1", "kind": "Terminal tasks: build, debug, configure, research", "url": "https://github.com/harbor-framework/terminal-bench-2-1", "commit": "d49e28f1e4ddd13d289e85a5f312a66750951932", "n_upstream": 89, … "subset_sizes": {"smoke": 3, "pilot": 50, "full": 87}}`
> `{"deep-swe": {"display": "DeepSWE v1.1", "short": "DeepSWE v1.1", "kind": "Long-horizon features and fixes in real repos (Go, Python, TS/JS, Rust)", "url": "https://deepswe.datacurve.ai", "commit": "0b9fabbb63b9104d678fe965e1632f2dd9eaa2ea", "n_upstream": 113, … "subset_sizes": {"smoke": 3, "pilot": 48, "full": 108}}`

`cells.csv` header (bucket raw):
`harness,model,effort,benchmark,path,rate,ci_low,ci_high,n_tasks,n_tasks_expected,n_trials,n_scored,n_pass,n_infra,cost_usd,cost_per_trial,cost_per_pass,tokens_per_trial,calls_per_trial,agent_s_per_trial,setup_score,setup_ci_low,setup_ci_high,setup_rank,release`

All 64 target `cells.csv` lines verbatim (bucket `results/cells.csv`):

```
harness,model,effort,benchmark,path,rate,ci_low,ci_high,n_tasks,n_tasks_expected,n_trials,n_scored,n_pass,n_infra,cost_usd,cost_per_trial,cost_per_pass,tokens_per_trial,calls_per_trial,agent_s_per_trial,setup_score,setup_ci_low,setup_ci_high,setup_rank,release
claude-code,Qwen/Qwen4-35B-A3B-FP8,high,deep-swe,results/claude-code/Qwen4-35B-A3B-FP8_high/deep-swe/,0.6049,0.5107,0.692,108,108,324,324,196,0,27.54,0.085,0.1405,19700000.0,111.0,2329.0,0.6186,0.5513,0.6858,1,0.1.20
claude-code,Qwen/Qwen4-35B-A3B-FP8,high,terminal-bench-2.1,results/claude-code/Qwen4-35B-A3B-FP8_high/terminal-bench-2.1/,0.6322,0.5273,0.7259,87,87,261,261,165,0,3.297,0.01263,0.01998,2122000.0,29.4,905.7,0.6186,0.5513,0.6858,1,0.1.20
claude-code,RecursiveSI/flint,default,deep-swe,results/claude-code/flint_default/deep-swe/,0.04938,0.02183,0.1079,108,108,723,324,16,399,289.7,0.4152,8.407,17390000.0,149.5,7079.0,0.2335,0.1778,0.2892,9,0.1.20
claude-code,RecursiveSI/flint,default,terminal-bench-2.1,results/claude-code/flint_default/terminal-bench-2.1/,0.4176,0.3196,0.5226,87,87,664,261,109,403,19.55,0.03599,0.08619,3058000.0,47.25,1025.0,0.2335,0.1778,0.2892,9,0.1.20
claude-code,deepseek-ai/DeepSeek-V4.1-Flash,high,deep-swe,results/claude-code/DeepSeek-V4.1-Flash_high/deep-swe/,0.6296,0.5356,0.7148,108,108,460,324,204,136,68.83,0.1487,0.2362,12950000.0,118.4,1399.0,0.7018,0.6391,0.7644,1,0.1.20
claude-code,deepseek-ai/DeepSeek-V4.1-Flash,high,terminal-bench-2.1,results/claude-code/DeepSeek-V4.1-Flash_high/terminal-bench-2.1/,0.7739,0.6756,0.8492,87,87,334,261,202,73,13.03,0.03222,0.04162,1524000.0,28.32,740.9,0.7018,0.6391,0.7644,1,0.1.20
claude-code,deepseek-ai/DeepSeek-V4.1-Flash,low,deep-swe,results/claude-code/DeepSeek-V4.1-Flash_low/deep-swe/,0.6512,0.5576,0.7345,108,108,422,324,211,98,48.19,0.1127,0.173,10740000.0,111.8,1244.0,0.6934,0.6297,0.7572,1,0.1.20
claude-code,deepseek-ai/DeepSeek-V4.1-Flash,low,terminal-bench-2.1,results/claude-code/DeepSeek-V4.1-Flash_low/terminal-bench-2.1/,0.7356,0.6344,0.8169,87,87,320,261,192,59,9.149,0.02304,0.03131,1135000.0,24.76,604.3,0.6934,0.6297,0.7572,1,0.1.20
claude-code,ricursiveAI/Ripple-65B-Preview,default,deep-swe,results/claude-code/Ripple-65B-Preview_default/deep-swe/,0.3796,0.2937,0.4738,108,108,690,324,123,366,2100.0,3.317,8.737,31070000.0,248.8,3384.0,0.4638,0.3956,0.5319,13,0.1.20
claude-code,ricursiveAI/Ripple-65B-Preview,default,terminal-bench-2.1,results/claude-code/Ripple-65B-Preview_default/terminal-bench-2.1/,0.5479,0.4435,0.6482,87,87,417,261,143,156,217.6,0.3723,0.6795,3028000.0,40.65,930.0,0.4638,0.3956,0.5319,13,0.1.20
claude-code,thinkingmachines/Inkling-2-Mini,max,deep-swe,results/claude-code/Inkling-2-Mini_max/deep-swe/,0.3395,0.2571,0.433,108,108,481,324,110,157,79.12,0.1691,0.4982,35000000.0,160.5,3670.0,0.415,0.3473,0.4826,11,0.1.20
claude-code,thinkingmachines/Inkling-2-Mini,max,terminal-bench-2.1,results/claude-code/Inkling-2-Mini_max/terminal-bench-2.1/,0.4904,0.388,0.5936,87,87,311,261,128,50,5.469,0.01828,0.03728,2769000.0,39.51,1112.0,0.415,0.3473,0.4826,11,0.1.20
claude-code,zai-org/GLM-5.3-Flash,high,deep-swe,results/claude-code/GLM-5.3-Flash_high/deep-swe/,0.571,0.4768,0.6603,108,108,388,324,185,64,120.4,0.2889,0.506,6569000.0,80.0,2562.0,0.615,0.5479,0.6821,5,0.1.20
claude-code,zai-org/GLM-5.3-Flash,high,terminal-bench-2.1,results/claude-code/GLM-5.3-Flash_high/terminal-bench-2.1/,0.659,0.5546,0.75,87,87,312,261,172,51,16.49,0.04576,0.06943,709100.0,19.32,769.6,0.615,0.5479,0.6821,5,0.1.20
claude-code,zai-org/GLM-5.3-Flash,low,deep-swe,results/claude-code/GLM-5.3-Flash_low/deep-swe/,0.537,0.4433,0.6282,108,108,354,324,174,30,62.08,0.1725,0.3211,4166000.0,67.45,1501.0,0.5923,0.5247,0.6598,1,0.1.20
claude-code,zai-org/GLM-5.3-Flash,low,terminal-bench-2.1,results/claude-code/GLM-5.3-Flash_low/terminal-bench-2.1/,0.6475,0.5428,0.7397,87,87,300,261,169,39,12.17,0.03716,0.05738,590400.0,18.21,652.7,0.5923,0.5247,0.6598,1,0.1.20
codex,Qwen/Qwen4-35B-A3B-FP8,high,deep-swe,results/codex/Qwen4-35B-A3B-FP8_high/deep-swe/,0.4444,0.3542,0.5385,108,108,326,324,144,2,24.17,0.07444,0.1675,18320000.0,129.4,1210.0,0.567,0.5006,0.6335,1,0.1.20
codex,Qwen/Qwen4-35B-A3B-FP8,high,terminal-bench-2.1,results/codex/Qwen4-35B-A3B-FP8_high/terminal-bench-2.1/,0.6897,0.5862,0.7771,87,87,261,261,180,0,3.13,0.01199,0.01739,2493000.0,36.6,532.0,0.567,0.5006,0.6335,1,0.1.20
codex,RecursiveSI/flint,default,deep-swe,results/codex/flint_default/deep-swe/,0.04012,0.01627,0.09557,108,108,453,324,13,129,195.8,0.3903,9.729,20590000.0,178.5,5255.0,0.2499,0.1944,0.3054,9,0.1.20
codex,RecursiveSI/flint,default,terminal-bench-2.1,results/codex/flint_default/terminal-bench-2.1/,0.4598,0.359,0.564,87,87,672,261,120,411,19.06,0.03561,0.07745,3444000.0,55.46,747.5,0.2499,0.1944,0.3054,9,0.1.20
codex,deepseek-ai/DeepSeek-V4.1-Flash,high,deep-swe,results/codex/DeepSeek-V4.1-Flash_high/deep-swe/,0.6481,0.5544,0.7317,108,108,361,324,210,37,34.62,0.09198,0.1419,13370000.0,134.4,1128.0,0.7053,0.6425,0.7681,1,0.1.20
codex,deepseek-ai/DeepSeek-V4.1-Flash,high,terminal-bench-2.1,results/codex/DeepSeek-V4.1-Flash_high/terminal-bench-2.1/,0.7625,0.6631,0.8396,87,87,291,261,199,30,7.669,0.02483,0.03257,1327000.0,30.21,527.0,0.7053,0.6425,0.7681,1,0.1.20
codex,deepseek-ai/DeepSeek-V4.1-Flash,low,deep-swe,results/codex/DeepSeek-V4.1-Flash_low/deep-swe/,0.6142,0.52,0.7006,108,108,344,324,199,20,27.68,0.07947,0.1294,10970000.0,123.1,1032.0,0.6883,0.625,0.7517,1,0.1.20
codex,deepseek-ai/DeepSeek-V4.1-Flash,low,terminal-bench-2.1,results/codex/DeepSeek-V4.1-Flash_low/terminal-bench-2.1/,0.7625,0.6631,0.8396,87,87,283,261,199,22,5.9,0.01988,0.02607,1132000.0,27.67,495.0,0.6883,0.625,0.7517,1,0.1.20
codex,ricursiveAI/Ripple-65B-Preview,default,deep-swe,results/codex/Ripple-65B-Preview_default/deep-swe/,0.4691,0.3777,0.5627,108,108,463,324,152,139,1415.0,2.513,5.356,24670000.0,218.3,2497.0,0.5583,0.4908,0.6259,1,0.1.20
codex,ricursiveAI/Ripple-65B-Preview,default,terminal-bench-2.1,results/codex/Ripple-65B-Preview_default/terminal-bench-2.1/,0.6475,0.5428,0.7397,87,87,360,261,169,99,139.8,0.3484,0.538,3019000.0,48.82,807.8,0.5583,0.4908,0.6259,1,0.1.20
codex,thinkingmachines/Inkling-2-Mini,max,deep-swe,results/codex/Inkling-2-Mini_max/deep-swe/,0.3642,0.2796,0.4582,108,108,328,324,118,4,47.41,0.1349,0.3705,28570000.0,163.2,3564.0,0.4426,0.3746,0.5107,1,0.1.20
codex,thinkingmachines/Inkling-2-Mini,max,terminal-bench-2.1,results/codex/Inkling-2-Mini_max/terminal-bench-2.1/,0.5211,0.4174,0.6229,87,87,262,261,136,1,4.046,0.01537,0.02949,2781000.0,43.87,1013.0,0.4426,0.3746,0.5107,1,0.1.20
codex,zai-org/GLM-5.3-Flash,high,deep-swe,results/codex/GLM-5.3-Flash_high/deep-swe/,0.3457,0.2627,0.4393,108,108,348,324,112,24,83.8,0.2431,0.7031,7146000.0,97.77,1544.0,0.5062,0.4404,0.5719,25,0.1.20
codex,zai-org/GLM-5.3-Flash,high,terminal-bench-2.1,results/codex/GLM-5.3-Flash_high/terminal-bench-2.1/,0.6667,0.5624,0.7568,87,87,419,261,174,158,25.8,0.06329,0.09494,1717000.0,37.89,662.8,0.5062,0.4404,0.5719,25,0.1.20
codex,zai-org/GLM-5.3-Flash,low,deep-swe,results/codex/GLM-5.3-Flash_low/deep-swe/,0.2623,0.1886,0.3524,108,108,346,324,85,22,72.46,0.2123,0.8093,6266000.0,94.03,1420.0,0.4339,0.3689,0.4989,25,0.1.20
codex,zai-org/GLM-5.3-Flash,low,terminal-bench-2.1,results/codex/GLM-5.3-Flash_low/terminal-bench-2.1/,0.6054,0.5003,0.7015,87,87,428,261,158,167,23.52,0.05714,0.09438,1578000.0,37.85,584.5,0.4339,0.3689,0.4989,25,0.1.20
oh-my-pi,Qwen/Qwen4-35B-A3B-FP8,high,deep-swe,results/oh-my-pi/Qwen4-35B-A3B-FP8_high/deep-swe/,0.5586,0.4646,0.6487,108,108,325,324,181,1,26.49,0.08175,0.1463,19040000.0,118.5,1907.0,0.5763,0.5079,0.6446,1,0.1.20
oh-my-pi,Qwen/Qwen4-35B-A3B-FP8,high,terminal-bench-2.1,results/oh-my-pi/Qwen4-35B-A3B-FP8_high/terminal-bench-2.1/,0.5939,0.4888,0.691,87,87,262,261,155,1,2.882,0.01104,0.01858,1884000.0,29.56,763.7,0.5763,0.5079,0.6446,1,0.1.20
oh-my-pi,RecursiveSI/flint,default,deep-swe,results/oh-my-pi/flint_default/deep-swe/,0.08333,0.04446,0.1508,108,108,344,324,27,20,124.3,0.3248,3.898,32450000.0,277.1,3115.0,0.2198,0.1633,0.2764,9,0.1.20
oh-my-pi,RecursiveSI/flint,default,terminal-bench-2.1,results/oh-my-pi/flint_default/terminal-bench-2.1/,0.3563,0.2637,0.4611,87,87,534,261,93,273,13.95,0.03162,0.08873,2664000.0,53.57,855.4,0.2198,0.1633,0.2764,9,0.1.20
oh-my-pi,deepseek-ai/DeepSeek-V4.1-Flash,high,deep-swe,results/oh-my-pi/DeepSeek-V4.1-Flash_high/deep-swe/,0.5525,0.4585,0.6428,108,108,335,324,179,11,35.14,0.1064,0.1926,13670000.0,117.5,1225.0,0.6172,0.5506,0.6839,21,0.1.20
oh-my-pi,deepseek-ai/DeepSeek-V4.1-Flash,high,terminal-bench-2.1,results/oh-my-pi/DeepSeek-V4.1-Flash_high/terminal-bench-2.1/,0.682,0.5782,0.7704,87,87,288,261,178,27,11.88,0.04008,0.05877,1962000.0,31.13,556.7,0.6172,0.5506,0.6839,21,0.1.20
oh-my-pi,deepseek-ai/DeepSeek-V4.1-Flash,low,deep-swe,results/oh-my-pi/DeepSeek-V4.1-Flash_low/deep-swe/,0.5679,0.4737,0.6574,108,108,329,324,184,5,26.4,0.081,0.1426,10340000.0,108.9,984.9,0.6077,0.5404,0.6751,23,0.1.20
oh-my-pi,deepseek-ai/DeepSeek-V4.1-Flash,low,terminal-bench-2.1,results/oh-my-pi/DeepSeek-V4.1-Flash_low/terminal-bench-2.1/,0.6475,0.5428,0.7397,87,87,287,261,169,26,6.764,0.02246,0.03469,1101000.0,26.94,391.5,0.6077,0.5404,0.6751,23,0.1.20
oh-my-pi,ricursiveAI/Ripple-65B-Preview,default,deep-swe,results/oh-my-pi/Ripple-65B-Preview_default/deep-swe/,0.3549,0.2711,0.4487,108,108,574,324,115,250,1562.0,4.281,12.06,38500000.0,315.7,4055.0,0.438,0.3701,0.5059,13,0.1.20
oh-my-pi,ricursiveAI/Ripple-65B-Preview,default,terminal-bench-2.1,results/oh-my-pi/Ripple-65B-Preview_default/terminal-bench-2.1/,0.5211,0.4174,0.6229,87,87,569,261,136,308,147.3,0.4306,0.8263,3611000.0,52.28,940.5,0.438,0.3701,0.5059,13,0.1.20
oh-my-pi,thinkingmachines/Inkling-2-Mini,max,deep-swe,results/oh-my-pi/Inkling-2-Mini_max/deep-swe/,0.3858,0.2994,0.48,108,108,328,324,125,4,69.66,0.1992,0.5164,43640000.0,208.5,3442.0,0.4439,0.3755,0.5123,1,0.1.20
oh-my-pi,thinkingmachines/Inkling-2-Mini,max,terminal-bench-2.1,results/oh-my-pi/Inkling-2-Mini_max/terminal-bench-2.1/,0.5019,0.399,0.6047,87,87,282,261,131,21,4.088,0.01563,0.03114,2856000.0,44.8,894.9,0.4439,0.3755,0.5123,1,0.1.20
oh-my-pi,zai-org/GLM-5.3-Flash,high,deep-swe,results/oh-my-pi/GLM-5.3-Flash_high/deep-swe/,0.5648,0.4707,0.6545,108,108,330,324,183,6,99.54,0.3033,0.537,6514000.0,90.82,2301.0,0.5774,0.5091,0.6458,20,0.1.20
oh-my-pi,zai-org/GLM-5.3-Flash,high,terminal-bench-2.1,results/oh-my-pi/GLM-5.3-Flash_high/terminal-bench-2.1/,0.59,0.485,0.6874,87,87,301,261,154,40,13.01,0.0377,0.0639,524100.0,21.0,785.4,0.5774,0.5091,0.6458,20,0.1.20
oh-my-pi,zai-org/GLM-5.3-Flash,low,deep-swe,results/oh-my-pi/GLM-5.3-Flash_low/deep-swe/,0.4414,0.3513,0.5354,108,108,334,324,143,10,59.77,0.1822,0.4129,4426000.0,87.19,1215.0,0.5463,0.479,0.6137,13,0.1.20
oh-my-pi,zai-org/GLM-5.3-Flash,low,terminal-bench-2.1,results/oh-my-pi/GLM-5.3-Flash_low/terminal-bench-2.1/,0.6513,0.5467,0.7431,87,87,285,261,170,24,13.56,0.03948,0.06061,730600.0,24.37,556.5,0.5463,0.479,0.6137,13,0.1.20
pi,Qwen/Qwen4-35B-A3B-FP8,high,deep-swe,results/pi/Qwen4-35B-A3B-FP8_high/deep-swe/,0.4475,0.3572,0.5415,108,108,325,324,145,1,9.55,0.02947,0.06586,6732000.0,87.59,1328.0,0.536,0.4681,0.6039,19,0.1.20
pi,Qwen/Qwen4-35B-A3B-FP8,high,terminal-bench-2.1,results/pi/Qwen4-35B-A3B-FP8_high/terminal-bench-2.1/,0.6245,0.5195,0.719,87,87,261,261,163,0,1.829,0.007007,0.01122,1237000.0,28.2,660.4,0.536,0.4681,0.6039,19,0.1.20
pi,RecursiveSI/flint,default,deep-swe,results/pi/flint_default/deep-swe/,0.1111,0.06471,0.1842,108,108,706,324,36,382,235.6,0.4447,4.003,17640000.0,153.5,7355.0,0.2548,0.1958,0.3138,9,0.1.20
pi,RecursiveSI/flint,default,terminal-bench-2.1,results/pi/flint_default/terminal-bench-2.1/,0.3985,0.302,0.5035,87,87,558,261,104,297,14.85,0.03015,0.07567,2402000.0,43.44,1086.0,0.2548,0.1958,0.3138,9,0.1.20
pi,deepseek-ai/DeepSeek-V4.1-Flash,high,deep-swe,results/pi/DeepSeek-V4.1-Flash_high/deep-swe/,0.6358,0.5418,0.7204,108,108,620,324,206,296,61.78,0.1022,0.1608,12670000.0,117.8,1753.0,0.6838,0.6196,0.748,9,0.1.20
pi,deepseek-ai/DeepSeek-V4.1-Flash,high,terminal-bench-2.1,results/pi/DeepSeek-V4.1-Flash_high/terminal-bench-2.1/,0.7318,0.6304,0.8136,87,87,309,261,191,48,7.961,0.02084,0.02847,831600.0,23.22,587.2,0.6838,0.6196,0.748,9,0.1.20
pi,deepseek-ai/DeepSeek-V4.1-Flash,low,deep-swe,results/pi/DeepSeek-V4.1-Flash_low/deep-swe/,0.608,0.5138,0.6949,108,108,571,324,197,247,47.16,0.08088,0.133,9681000.0,106.6,1538.0,0.6757,0.6115,0.7398,1,0.1.20
pi,deepseek-ai/DeepSeek-V4.1-Flash,low,terminal-bench-2.1,results/pi/DeepSeek-V4.1-Flash_low/terminal-bench-2.1/,0.7433,0.6426,0.8234,87,87,304,261,194,43,6.463,0.01709,0.02299,671400.0,21.7,579.4,0.6757,0.6115,0.7398,1,0.1.20
pi,ricursiveAI/Ripple-65B-Preview,default,deep-swe,results/pi/Ripple-65B-Preview_default/deep-swe/,0.4352,0.3455,0.5293,108,108,669,324,141,345,1387.0,2.716,6.24,24580000.0,201.0,3390.0,0.5356,0.468,0.6032,1,0.1.20
pi,ricursiveAI/Ripple-65B-Preview,default,terminal-bench-2.1,results/pi/Ripple-65B-Preview_default/terminal-bench-2.1/,0.636,0.5312,0.7294,87,87,387,261,166,126,120.1,0.2915,0.4583,2411000.0,41.59,893.0,0.5356,0.468,0.6032,1,0.1.20
pi,thinkingmachines/Inkling-2-Mini,max,deep-swe,results/pi/Inkling-2-Mini_max/deep-swe/,0.3735,0.288,0.4676,108,108,326,324,121,2,49.08,0.1465,0.3922,31200000.0,168.0,4004.0,0.4377,0.3695,0.5059,11,0.1.20
pi,thinkingmachines/Inkling-2-Mini,max,terminal-bench-2.1,results/pi/Inkling-2-Mini_max/terminal-bench-2.1/,0.5019,0.399,0.6047,87,87,263,261,131,2,4.186,0.01549,0.03086,2781000.0,44.74,1089.0,0.4377,0.3695,0.5059,11,0.1.20
pi,zai-org/GLM-5.3-Flash,high,deep-swe,results/pi/GLM-5.3-Flash_high/deep-swe/,0.5926,0.4983,0.6805,108,108,418,324,192,94,107.6,0.2534,0.4275,6873000.0,90.15,2088.0,0.6507,0.5852,0.7162,5,0.1.20
pi,zai-org/GLM-5.3-Flash,high,terminal-bench-2.1,results/pi/GLM-5.3-Flash_high/terminal-bench-2.1/,0.7088,0.6061,0.7938,87,87,310,261,185,49,10.39,0.02845,0.04014,419500.0,17.54,690.6,0.6507,0.5852,0.7162,5,0.1.20
pi,zai-org/GLM-5.3-Flash,low,deep-swe,results/pi/GLM-5.3-Flash_low/deep-swe/,0.5062,0.4133,0.5986,108,108,366,324,164,42,48.82,0.1292,0.2552,3259000.0,70.21,1438.0,0.5711,0.5032,0.6389,1,0.1.20
pi,zai-org/GLM-5.3-Flash,low,terminal-bench-2.1,results/pi/GLM-5.3-Flash_low/terminal-bench-2.1/,0.636,0.5312,0.7294,87,87,297,261,166,36,9.719,0.02506,0.03941,455900.0,16.93,601.7,0.5711,0.5032,0.6389,1,0.1.20
```

Per-cell `summary.json` example (bucket raw, HTTP 200):
`results/oh-my-pi/GLM-5.3-Flash_low/deep-swe/summary.json` →
`{"benchmark": "deep-swe", "board": {"agent_s_per_trial": 1215.0, "calls_per_trial": 87.19, "ci": [0.3513, 0.5354], "cost_per_pass": 0.4129, "cost_per_trial": 0.1822, "cost_usd": 59.77, … "n_pass": 143, "n_scored": 324, "n_tasks": 108, "n_trials": 334, "rate": 0.4414, … "versions": ["18.18.3"]}, "effort": "low", "harness": "oh-my-pi", "model": "zai-org/GLM-5.3-Flash", "path": "results/oh-my-pi/GLM-5.3-Flash_low/deep-swe/", "release": "0.1.20"}`

Conflicts: **none** found between live `/api/index` (14:05:37Z), bucket `index/public.json`
(11:59:46Z), bucket `results/cells.csv`/`results/index.json` (release 0.1.20), and the
built-in browser capture (§7) — all four agree on every target number checked.

Files kept in `work/l1/`: `hf_space.json`, `hf_tree.json`, `tree2.json`, `tree_full.json`,
`hf_commits.json`, `hf_commits3.json`, `hf_datasets.json`, `hf_datasets_harnesshub.json`,
`app.py`, `config.py`, `bucket.py`, `results.py`, `harnesses.json`, `models.json`,
`benchmarks.json`, `README.md`, `CHANGELOG.md`, `board.html`, `api_index.json`, `api_index2.json`,
`api_latest.json`, `api_index_headers.txt`, `bucket_public.json`, `bucket_cells.csv`,
`bucket_results_index.json`, `bucket_results_readme.md`, `bucket_results_tree.json`,
`bucket_index_tree.json`, `sample_summary.json`, `sample_cell_summary.json`, `frag_*.md`.
