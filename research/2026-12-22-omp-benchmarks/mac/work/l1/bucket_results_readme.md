# Harness Leaderboard results (v0.1.20)

This folder holds exactly the trials the live [Harness Leaderboard](https://huggingface.co/spaces/harness-hub/harness-leaderboard) counts at release **v0.1.20**, one row per trial,
with the board's own numbers next to them. It is rebuilt from the same scan and scoring code as the board every time the public
board changes, so its numbers equal the board's. 392 cells, 131631 trials.

The `runs/<run_id>/...` folders hold each run’s available logs, trajectories and verifier output.
This folder links to those files. `experiments/` lists public runs of released models and harnesses. `releases/` keeps a frozen copy of each
past board (its README explains). `audits/` holds raw reports of trajectory scans
(`audits/atif-scan/`); `audits/README.md` says which of them are dated and what replaced them.

## Layout

```
results/
  README.md                     this file
  index.json                    release, every cell and setup with its board numbers, sha256 of every file
  cells.csv                     one row per cell: harness, model, effort, benchmark, score and counts
  trials.csv.gz                 every trial row of every cell in one file
  <harness>/
    <model>_<effort>/           e.g. GLM-5.3-Flash_low, flint_default
      summary.json              the setup's board numbers: score over the benchmarks (`macro`), CI, rank, cost
      <benchmark>/
        summary.json            the cell's board numbers: pass rate (`rate`), CI, tasks, trials, cost, tokens, calls
        trials.csv              one row per trial (schema below)
```

Only the released harnesses and models of the public board appear, at the full stage. Smoke and pilot runs, trials of
other harness versions, and harnesses or models not released yet are not here.

## Loading

```python
import pandas as pd
base = "https://huggingface.co/buckets/harness-hub/harness-leaderboard/resolve/results/"
trials = pd.read_csv(base + "trials.csv.gz")
cells = pd.read_csv(base + "cells.csv")
one = pd.read_csv(base + "claude-code/GLM-5.3-Flash_low/terminal-bench-2.1/trials.csv")
```

A trial’s available files (trajectory, agent log, verifier output) are at `https://huggingface.co/buckets/harness-hub/harness-leaderboard/tree/<trial_path>`.

## trials.csv

| column | meaning |
|---|---|
| `harness` | the harness as the board names it (a variant that replaces a harness's cells shows under that harness) |
| `model` | the model's Hugging Face id |
| `effort` | the reasoning effort (`default` for models without an effort setting) |
| `benchmark` | the benchmark |
| `task` | the task name |
| `attempt` | 1, 2 or 3: the scored attempt's number for this task, earliest first; empty for infra-excluded trials |
| `verdict` | `pass`, `fail` or `infra-excluded` (see Verdicts) |
| `verdict_reason` | how the verdict came about (see Verdicts) |
| `reward` | the verifier's reward (empty when grading did not run) |
| `cost_usd` | metered tokens times the price the board uses for this setup (cached input at its rate), blank when unknown |
| `cost_known` | yes for measured usage or a trial with no agent start, no for lost or incomplete usage |
| `input_tokens` | input tokens the meter counted, cached ones included |
| `cached_tokens` | cached input tokens |
| `output_tokens` | output tokens |
| `tokens` | input + output tokens (the board's tokens per trial) |
| `calls` | model calls |
| `model_s` | seconds spent waiting for the model |
| `agent_s` | seconds the agent ran |
| `trial_s` | seconds the whole trial took |
| `harness_version` | the harness version that ran |
| `provider` | the inference provider that served the trial |
| `refill` | `yes` when the trial ran on another harness build to fill an open slot of the cell (the Method states these) |
| `trial_id` | the trial's unique id |
| `trial` | the trial's folder name |
| `run_id` | the run whose folder holds the trial (the bucket keeps one copy of each trial) |
| `reused_from` | the run that produced the trial, when a later run reused it |
| `trial_path` | the trial's folder in this bucket; a folder held back because it holds a piece of a credential is named by a rule in its run's `invalid.json` |

## Verdicts

- `pass`: the verifier's reward is 1 (`verdict_reason` `reward`).
- `fail`: a reward below 1 or none (`reward`); or a rule in the run's `invalid.json` counts the trial as a fail, for example
  after a reading found that the agent got access to the answer (`invalid_rule`); or the model received the task's answer
  key (`answer_key`); or the provider kept failing on the task, so its open attempts count as fails (`provider_exhausted`).
- `infra-excluded`: the agent never got to work or the infrastructure failed (sandbox, harness install, provider error,
  grading crash; `infra_failure`), or a rule marks it so (`invalid_rule`). Shown in the board's error rate, not scored.

Trials a rule leaves out, cancelled trials and scored attempts beyond the third of a task are not on the board and not here.
A cell's pass rate (`rate`) is the mean over its tasks of each task's share of passed attempts; the setup's score (`macro`)
is the mean of its benchmarks' rates. The board's Method page explains every rule.

## Consistency

`index.json` is written last and lists the sha256 of every other file: a reader who checks the hashes never mixes two
releases. Each `summary.json` carries the release it belongs to.
