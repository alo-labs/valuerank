# One tool, a short prompt and a meter

Family Digital Foundation · runs 8–9 December 2026 · package 10 December 2026

Freehand (Zeng et al., "Freehand: The Bitter Lesson Comes to Agent Harnesses", arXiv 2612.02442) argues
that an agent harness should decide as little as it can for the model. It offers one execution tool, a
context the model edits itself, a meter of what the run has used, and a prompt that prescribes nothing.
The paper reports that this costs 45% less than a model's own harness, at the same accuracy or better.

We tested that against a production agent loop that already gave the model a single tool, a Python
interpreter. The test ran 36 tasks of our own on Claude Opus 5.5 and Claude Sonnet 5.5. It compared
Freehand's design, our loop, five variants that take Freehand apart one piece at a time, and Claude Code
itself: **600 recorded runs** in all. We then put what worked into the loop and shipped it.

- **Claude Code cost about twice as much for the same answers on short tasks.** That is 1.94× on Opus
  and 2.05× on Sonnet, and 1.41× and 1.31× on long tasks. Both solved essentially every task. The
  difference is what each call carries: Claude Code sent about 28,000 input tokens a call, the one-tool
  loop about 6,000, over about the same number of calls.
- **What the model reads saved money; what it could do to its context did not.** Freehand's framing,
  one sentence saying that printed output is re-sent on every step, and a meter line after each step
  cut our own loop's cost by 21% on Opus's short tasks and 13% on its long ones. They cut Sonnet's by
  10% on long tasks (8% on short, within noise), and time by 15–17%. Scores did not change.
- **No model ever edited its own context**, one of Freehand's mechanisms: 0 edits in 96 runs. No task came
  near the context window, though, where that mechanism is meant to matter.
- **A minimal prompt has a floor.** With no prompt but "go" and the task in a file beside it, Opus found
  its task in none of 60 runs. Told "be curious", it found and solved it in 11 of 24.

## Start here

| | |
|---|---|
| [LESSONS.md](LESSONS.md) | what we would tell anyone building an agent loop, each lesson with its evidence |
| [RESULTS.md](RESULTS.md) | every table: Claude Code, the short and long tasks, what each part saves, how the arms spend, the unprompted runs, the spend. Generated from the runs, not written by hand |
| [METHOD.md](METHOD.md) | the tasks, the arms, the models, the statistics, the limits, and how this repository's harness differs from the one the runs used |
| [`harness/`](harness) | a small harness that reruns the experiment: the loop (`agent.py`), a Python interpreter in a Docker container (`sandbox.py`, `repl.py`), Claude Code in a container of its own (`claude_code.py`), and the driver (`run.py`) |
| [`tasks/`](tasks) | the 36 tasks: each has a seeded generator, an independent reference solution, and an answer key |
| [`results/original/runs.csv`](results/original/runs.csv) | the 600 runs, one row each: arm, model, task, score, cost, time, tokens, and what the model did |
| [`stats/`](stats) | the statistics (`stats.py`) and the generator of `RESULTS.md` (`results.py`) |

## Rerun it

You need Docker, [uv](https://docs.astral.sh/uv/), and an Anthropic API key. Claude Code needs a key in
its container, so the harness takes one key, as `ANTHROPIC_API_KEY`, for every arm.

```sh
uv sync
docker build -f harness/Dockerfile --target interpreter -t one-tool-agent:interpreter .
docker build -f harness/Dockerfile --target claude-code -t one-tool-agent:claude-code .   # for the claude-code arm
uv run --group tasks python -m harness.make_tasks    # every task's data/, checked against its key (~15 min)

export ANTHROPIC_API_KEY=...
uv run python -m harness.run --out results/mine --short --arms minimal,claude-code --models opus,sonnet
uv run python -m stats.results --runs results/mine --base minimal
```

That reruns the headline: 96 runs of the 24 short tasks. The original runs of those arms cost about $5
for the loop and $10 for Claude Code at list prices. `--cap-usd` (default $50) stops new runs once a
results folder has spent that much. Runs already going finish, so with `--parallel 4` (the default) the total
can pass the cap by up to four runs' budgets.

- **Arms** (`--arms`): `minimal`, `framed`, `prescriptive`, `freehand`, `freehand-no-meter`, `no-prompt`,
  `be-curious` and `claude-code`, as [METHOD.md](METHOD.md) describes them.
- **Tasks:** `--short` runs the 24 short tasks; leave it out to add the 12 long ones (90 minutes and $15
  a run at most). `--only` takes task ids.
- **Rounds:** `--rounds 2` reruns every pair, into the same folder.
- **Records:** each run is a row of `runs.jsonl` and a full record (`runs/<run>.json.gz`): the system
  prompt, the conversation, every call's usage. A run already recorded is skipped, so a stopped run picks
  up where it left off.

**The sandbox.** The model's code runs in its own container. The container has no network and a
read-only root. It holds one folder of yours, the run's working directory, and runs as you. The API key
never enters it.

**Claude Code's container is not a sandbox.** It runs with its permission prompts off
(`--permission-mode bypassPermissions`), an open network and the API key in its environment, as Claude
Code needs to call the API. Its web tools are denied, but its shell can read the key and reach any host,
and whatever it prints is kept in that run's record. Give the `claude-code` arm a key of its own with a
low spend limit, and read its records before you share them.

**What will not match exactly.** This harness is smaller than the one the runs used. It has no `sdk`
object in the interpreter, so the old guide loses the sentence that sent Opus to `sdk.help()`. It calls
the Messages API directly, with caching, where the short tasks originally ran uncached and had their
cached cost modelled. Expect lower costs for the loop, and so a larger ratio against Claude Code. Expect a
smaller gap between `prescriptive` and `minimal` on the short tasks. [METHOD.md](METHOD.md) lists every
difference.

`uv run pytest` runs the tests: the loop against a stand-in API, the interpreter, and the sandbox in
Docker when the image is built. None calls the API.

## Licence

[MIT License with the Commons Clause](LICENSE), from Family Digital Foundation, for everything here: the
code, the tasks, the data and the documents. In short: you may use, copy and change all of it, including
inside your own company, and publish what you learn from it. You may not sell it: no product or service
offered to others for a fee whose value comes entirely or substantially from this software, hosting and
consulting included. That condition makes this a source-available licence, not an open-source one. The
licence text governs; this summary does not.

The prompts adapt Freehand's (https://github.com/microsoft/FreeHand), MIT, Copyright (c) Microsoft
Corporation; that text keeps its own MIT terms: [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md). The
`claude-code` image installs Anthropic's Claude Code from npm when you build it; Claude Code is not part of
this repository, and its use is under Anthropic's terms.

Security problems go privately to [SECURITY.md](SECURITY.md)'s route; contributions are described in
[CONTRIBUTING.md](CONTRIBUTING.md).
