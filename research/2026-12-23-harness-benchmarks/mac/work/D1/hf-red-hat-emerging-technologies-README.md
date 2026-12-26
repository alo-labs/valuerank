---
title: Coding Agent Leaderboard
emoji: 🥇
colorFrom: green
colorTo: indigo
sdk: gradio
app_file: app.py
pinned: true
license: mit
short_description: Compare coding agent models + harnesses
sdk_version: 5.43.1
tags:
- leaderboard
---

# Coding Agent Leaderboard

Compare coding-agent models and harnesses across benchmark performance, cost, latency, and token usage.

## Leaderboard views

### Efficiency

The **Efficiency** tab compares benchmark score with resource use for one selected benchmark at a time. Keeping the view benchmark-specific avoids misleading comparisons when model and harness combinations have incomplete benchmark coverage.
The generalized performance-vs-resource chart covers tokens, cost, and agent time in one benchmark-specific view.

The scatter plot supports three resource metrics on the x-axis:

- **Total tokens**: mean total token usage per task.
- **Cost per task**: the repository's reported `mean_cost_usd_per_task` value, in USD.
- **Agent time per task**: the repository's reported `mean_agent_time_seconds_per_task` value, in seconds.

Only positive, available values for the selected resource are plotted. Missing, zero, and negative values are treated as unavailable rather than as perfect efficiency. The UI reports how many runs for the selected benchmark were excluded for the chosen resource metric.

Scores are stored internally as fractions from 0 to 1 and displayed as percentages. Point labels are optional and coloring can be grouped by **Model** or **Harness**. Linear and logarithmic resource axes are available.

#### Pareto frontier

For all three resource metrics, lower resource use and higher score are better. A displayed run is Pareto-efficient when no other valid run on the selected benchmark:

- uses an equal or lower amount of the selected resource, and
- achieves an equal or higher score,

with at least one strict improvement. Tied nondominated points are preserved. The dashed line connects the Pareto-efficient observations.

#### Ranking table

The ranking table remains benchmark-specific and begins with **Model**, **Harness**, and **Benchmark**. Displayed scores are rounded to one decimal place without reducing the precision used for calculations.

**Tokens Per Solved Task** remains available in the table as a reference metric even though it is no longer an Efficiency scatter x-axis option. It is defined as `Total Tokens Per Task / Score`, where Score is the fractional value from 0 to 1. It is unavailable when total token data is missing/non-positive or when Score is zero or negative.

#### Color palettes and themes

The Efficiency chart uses the shared palette registry and supports Citrus, Okabe-Ito, High contrast, Rainbow, Grayscale, Viridis, Plasma, and Cividis palettes with light and dark chart backgrounds.

## Benchmark inclusion in rankings

The **Paired Comparisons** rankings only include benchmarks listed in `INCLUDED_BENCHMARKS` in [`src/rankings.py`](./src/rankings.py). Benchmarks are added there once they have enough coverage. To enable a benchmark in the rankings, add its exact `benchmark.name` to that list.

## Adding a New Leaderboard Entry

Create a pull request adding a new entry to the `results/` folder. See [`results/rh-swe-bench-qwen3-8-27b-opencode.json`](./results/rh-swe-bench-qwen3-8-27b-opencode.json) for an example result. The app loads every `results/*.json` file through the `Result` model at startup, so a correctly shaped new file is included in the leaderboard views without a code change.

`coding_agent_bench/scripts/calculate_metrics.py` can generate a candidate JSON
from Harbor artifacts plus per-job metadata. A person must review dataset scope,
errors, metadata and metrics before submitting it here. CAB queue/CLI jobs also
automatically save `leaderboard-result.json` after any exit with a Harbor result,
usable task lock, and known dataset source,
including failed, paused, and stopped runs. `run` retains status and progress;
resuming refreshes the same snapshot. Model IDs and dataset names come from the
job inputs, with Hub refs or GitHub commits retained. Unknown fields remain null.
Benchmark versions are not inferred from a shared catalog or task count. Harness `version` is
optional for older results and retained when supplied. Known agents accept a
compact object such as `"harness": {"name": "OpenCode", "version": "1.18.1"}`;
the YAML catalog in `src/result_catalog.yaml`, loaded and validated by
`src/models.py`, supplies their URL and OSS status. Run-specific
skills belong in `configuration.skills`. Existing full harness objects (including
`harness.skills`) still load, with their explicit fields taking precedence.
Null catalog-backed fields are treated as missing; non-null submitted facts
still override the catalog, including explicit `false` license flags.
Unknown model/harness catalog facts may be omitted rather than guessed.
For models, `is_oss` means publicly available weights, including open-weight
models with custom or restricted licenses. It does not imply unrestricted
commercial use; consult the model's license for its terms.
The CSV exporter uses the same `Result` enrichment as the dashboard and retains
dataset configuration/provenance, run status, and `model.gpu_type` /
`model.gpu_count`. Run `python -m src.results_to_csv` to regenerate
`results.csv`; the update workflow also runs when the catalog or loader changes.
CAB supplies the dataset name without its requested ref suffix, or an explicitly
provided display name. It does not apply benchmark-specific naming rules.
The leaderboard preserves submitted benchmark names and URLs, including older
entries. Source repos, revisions, task counts and `benchmark.id` remain per-result;
a shared name or URL does not imply equal hashes.
`model.gpu_type` and `model.gpu_count` are optional together and
record the allocated model-serving accelerator (for example, `H200` and `8`).
Older candidates with GPU fields under `environment` still load; enrichment
moves that allocation to `model`, with an explicit model allocation taking precedence.
Environment describes where Harbor runs, not the model-serving hardware.
`model.kv_cache_dtype` optionally records the configured vLLM KV-cache dtype
(for example, `fp8` or `auto`), independently of model weight `precision`.
It comes from per-run CAB metadata, not the static catalog, and is retained in
CSV as `model.kv_cache_dtype`. Omitted/unknown values remain null; `auto` does
not claim a resolved runtime dtype. Existing results for model IDs with an
explicit CAB serving configuration have been backfilled from that configuration
by request, not verified against historical server logs. Other historical
values remain unknown; the loader never fills them from the catalog.
In **Results Explorer**, enable **KV Cache Dtype** under **Select Columns to
Display** to show it. This column is hidden by default; unknown values are blank.
Mixed precision labels use `+` (for example, `nvfp4+fp8`); GPT-OSS uses `mxfp4`.
Compact model objects resolve `name`, `url`, OSS status, and parameter count
from `(repo, precision)`. If that exact combination is not cataloged, only facts
that agree across the model's catalog variants are used; the submitted precision
is never inferred or rewritten. Keep the expected task count for completeness
validation and precision to disambiguate model variants. The environment defaults
to Harbor when its name and URL are omitted; explicit values remain supported.
For GitHub-repository
datasets, `benchmark.dataset_source` records the repository, requested ref,
resolved commit SHA, and selected subdirectory in the originating job's
metadata; the commit is the immutable revision identifier.

Saved results use compact model identifiers (for example,
`"model": {"repo": "Qwen/Qwen3.8-27B", "precision": "bf16"}`) and harness
names/versions rather than repeating static catalog facts. Harness links come
from their official upstream repositories in the catalog, not historical fork
URLs. The catalog may also contain models planned for future runs; it does not
create result rows. Preserve run-specific configuration, hardware, precision,
and metrics in each result. Existing benchmark labels and dataset details are
not rewritten during compaction.

`python -m scripts.compact_results` previews the compact-file migration;
`--write` applies it after validating all input files. It refuses to drop facts
that the loader cannot recover, except for official harness URL normalization
and treating empty model URLs as unknown.

New CAB snapshots also carry `benchmark.id`, derived from the source, pinned
revision, directory, and Harbor's resolved set of canonical selected task
names. Equivalent selectors that produce the same task set share an ID.
Views and paired comparisons keep
different IDs separate even when `benchmark.name` is identical. Existing files
without an ID retain their historical name-based grouping. The readable name
is preserved in JSON; comparison labels include the scope ID.
The Rankings benchmark selector intentionally uses the submitted display name;
paired comparisons still separate dataset IDs within that selection. Reviewers
can supply distinct display names when revisions should be separate choices.

Results are mirrored to the production Hugging Face Space only as part of a release: bump `VERSION` in the same PR when the new result should go live. Merges to `stage` are mirrored automatically to the staging Space.

Do not change the result JSON schema for Efficiency analysis. The feature uses resource and performance metrics already present in the existing result model.

## Development

1. Install dependencies:

   ```sh
   pip install -r requirements.txt

   # or

   uv venv
   uv pip install -r requirements.txt
   ```

2. Run the app:

   ```sh
   python app.py
   ```

3. Run tests:

   ```sh
   pytest
   ```

## Releasing

Versions are managed with git tags. The `VERSION` file is the single source of truth for the version number (shown in the app header). Each release is tagged `v<VERSION>` on `main` by CI.

Deployment targets:

- **Production** (`red-hat-emerging-technologies/coding-agent-leaderboard`): only when a commit that changes `VERSION` lands on `main`. Other pushes to `main` do not deploy.

To cut a release, bump the version in your PR:

```sh
make bump VERSION=1.2.3             # writes VERSION and commits "Bump version to 1.2.3"
git push                            # open / update your PR as usual
```

When the PR is merged into `main`, the **Release to HF Space (production)** workflow creates the `v1.2.3` tag on the merge commit and pushes it to the Space. If a tag for the current `VERSION` already exists, the workflow fails rather than moving the tag, so bump to a new number for every release.

To redeploy an existing release (e.g. after a manual edit on the Space), run the workflow from the Actions tab and supply the tag.

## Manual validation

After automated checks pass, launch the app from a clean process with `python app.py` and verify the Efficiency view in a real browser. Unit tests and figure-level smoke tests do not replace this browser validation.

### Efficiency behavior

- Confirm there is no **All benchmarks** option and that a valid benchmark is selected by default.
- Confirm **Color By** offers only **Model** and **Harness**.
- Confirm the resource selector offers **Total tokens**, **Cost per task**, and **Agent time per task**.
- Switch through all three resource metrics and verify axis labels and hover formatting.
- Verify the Pareto frontier for all three metrics.
- Verify linear and logarithmic scales where valid.
- Verify point labels off and on.
- Confirm the ranking table starts with **Model**, **Harness**, **Benchmark**, shows scores to one decimal place, and retains **Tokens Per Solved Task**.
- Confirm the existing Leaderboard and Benchmark Runs tabs still work without new terminal tracebacks.

### Responsive layout verification

- Restart the app from a clean launch.
- Open **Efficiency** as the first non-default tab and confirm the plot is not squished.
- Switch away from Efficiency and back several times.
- Resize the browser narrower and wider.
- Confirm the plot resizes correctly without requiring a control change.
- Verify there is no legend overlap or clipping.
- Verify the ranking table below does not force the plot into a narrow column.
- Repeat the checks with point labels off and on, Pareto off and on, each resource metric, and light and dark plot backgrounds.
- Also switch **Leaderboard → Efficiency** and **Benchmark Runs → Efficiency** to confirm hidden-tab initialization does not collapse the chart.

### PR completion report

The final PR report should state the files changed, metric definitions, tests and results, data-quality limitations, and whether the app was manually verified. For the responsive-layout fix, it must additionally record:

- the root cause of the initial squished-chart issue;
- the exact responsive-layout fix used; and
- whether the behavior was manually verified from a fresh app launch.
