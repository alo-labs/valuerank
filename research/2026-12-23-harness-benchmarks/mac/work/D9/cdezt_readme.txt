# Agent Benchmark Lab

**English** | [简体中文](#简体中文)

An evidence-backed laboratory for evaluating real coding-agent combinations:

```text
harness x model x fixed task cohort x environment x budget profile
    -> raw evidence + multi-dimensional scores + uncertainty
```

## What It Is

Agent Benchmark Lab helps answer two different practical questions:

- **Current-configuration comparison:** Which of Claude Code, opencode, Codex, Aider, Antigravity CLI, MimoCode, Grok, or another CLI works best with the model each tool is currently configured to use?
- **Strict same-model comparison:** Which harness is stronger only after every adapter can select, and its output verifies, the same model identity?

It is not a generic model leaderboard. It does not disguise outcomes from different evaluators as one universal score.

## Current Maturity

The project can run isolated tasks, public and hidden tests, protected-file integrity checks, real CLI adapters, repeated task/suite/matrix experiments, resumable runs, reports, and separate local versus official SWE-bench result tracks.

It cannot yet honestly claim that one harness is generally stronger than another. That requires at least three identified real configurations, three repetitions each, and empirical task-discrimination evidence from `screening-report`. The current selection-ready task count is intentionally zero.

`comprehensive-screening-v1` is the fixed full cohort:

- 11 local comparative tasks spanning expert to easy.
- 9 hard SWE-bench Verified ranking candidates.
- 1 diagnostic tail task, visible but excluded from official ranking rate.

It reports three complementary views:

1. **Local scorecard:** ten local dimensions, verified coverage, domain axes, mean, variance, and confidence intervals.
2. **Official SWE resolution track:** official `resolved / scorable attempts` and resolution rate.
3. **`balanced-v1` decision index:** 55% local verified-normalized score + 45% official SWE resolution rate. It is a transparent personal selection aid, not an objective benchmark total.

Official evaluator errors are not model failures. Official tasks never enter the local total, domain axes, radar charts, or matrix ranking.

The current launcher simplifies running, but it still assumes a prepared
developer environment. Automatic prerequisite repair and a standalone native
macOS app are planned future work; this repository does not yet claim a
zero-setup experience.

## Documentation

| Audience | Document | Purpose |
| --- | --- | --- |
| Users | [User guide](docs/user_guide.md) | Setup, smoke runs, matrices, full cohort, statistics, recovery, and result interpretation. |
| Developers and future agents | [Developer guide](docs/developer_guide.md) | Architecture, task/adapter/scorer/report extensions, tests, recovery, and maintenance rules. |
| Result reviewers | [Benchmark readiness audit](docs/benchmark_readiness_audit.md) | Known scientific limits and the path to higher-confidence conclusions. |
| Maintainers | [Handoff](docs/handoff.md) and [next-agent prompt](docs/next_agent_prompt.md) | Current status, hard rules, and unfinished work. |
| Scoring readers | [Scoring specification](docs/scoring.md) and [capability taxonomy](docs/capability_taxonomy.md) | Weights, evidence status, statistics, and domain axes. |
| Corpus contributors | [Corpus strategy](docs/corpus_strategy.md) and [task provenance](docs/task_provenance.md) | Local tasks, SWE-bench, Terminal-Bench, and licensing boundaries. |

## Quick Start

Install browser-verification prerequisites once:

```bash
python3 -m pip install -r requirements-browser.txt
npm ci
npx playwright install chromium
```

Check the local environment without spending model tokens:

```bash
PYTHONPATH=src python3 -m agent_benchmark.cli.main doctor
PYTHONPATH=src python3 -m agent_benchmark.cli.main validate
PYTHONPATH=src python3 -m agent_benchmark.cli.main audit
PYTHONPATH=src python3 -m agent_benchmark.cli.main list-adapters
PYTHONPATH=src python3 -m agent_benchmark.cli.main list-suites
```

Run a low-cost real-adapter smoke test:

```bash
PYTHONPATH=src python3 -m agent_benchmark.cli.main run \
  --task python-bugfix --adapter claude-code \
  --model unspecified --repetitions 1
```

`--model unspecified` means “use this CLI's current default model and record any observed identity.” It compares current full configurations, not a same-model harness experiment.

### One Friendly Command

On macOS, install the short command once from the repository:

```bash
./benchmark install
```

Then create a folder for one experiment, enter it, and run one short command:

```bash
mkdir -p ~/Documents/claude-benchmark-2026-07
cd ~/Documents/claude-benchmark-2026-07
agent-benchmark claude-code
```

It runs doctor and preflight, uses the fixed full cohort with three repetitions, writes every artifact into the **current directory**, refreshes `./dashboard/index.html`, and opens the dashboard when finished. This command always uses the harness's current default model; it is the normal path. Claude Code and OpenCode default runs each perform one isolated structured identity probe before task 1; OpenCode reads its model from the temporary session export. Antigravity CLI can run through `agy --print` and accepts `--model`, but its current print mode does not expose reliable default-model or structured telemetry, so the report keeps that evidence pending rather than guessing. The TUI is a Rich-managed, full-width alternate-screen run surface rather than a hand-written ANSI cursor loop; it shows current work, verified model identity, progress, context, and real lifecycle/workspace activity. Recoverable state is saved in `suite-*/live_status.json`. A smaller cohort remains `agent-benchmark opencode hard-discrimination`; explicit `--model`, `--suite`, and `--repetitions` options are documented in the user guide as advanced overrides.

## Run The Full Fixed Cohort

Run the no-cost preflight first:

```bash
PYTHONPATH=src python3 -m agent_benchmark.cli.main preflight-matrix \
  --suite comprehensive-screening-v1 \
  --adapters claude-code --models unspecified \
  --budget-profiles stress --repetitions 3
```

Then run the cohort:

```bash
PYTHONPATH=src python3 -m agent_benchmark.cli.main run-suite \
  --suite comprehensive-screening-v1 \
