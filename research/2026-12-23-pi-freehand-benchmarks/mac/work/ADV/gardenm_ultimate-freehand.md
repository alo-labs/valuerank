# Freehand workers for Ultimate

Keep talking to @ultimate as usual. Give a bounded, text-only task to a Freehand child in a dedicated Git worktree. Pi Durable owns the child and records the handoff. Freehand runs the model, shell and editable transcript. The adapter makes no extra model request for dispatch or summarization.

Tested with Ultimate 2026.12.1, Pi Durable and Pi AI 1.10.0, and Freehand 0.1.5 using headless JSON event schema 1.

## Benchmark results

### Redux Toolkit bug fix

Both workers fixed a real RTK Query bug where a lazy trigger could return stale data while a refetch was in flight. They received the same brief, dependencies, and pre-fix commit (`8178e7f`) in fresh worktrees, using GPT-6.1 Sol with high reasoning effort. See the [bug report](https://github.com/reduxjs/redux-toolkit/issues/4650) and [historical upstream fix](https://github.com/reduxjs/redux-toolkit/pull/4651).

| Measure | Stock Ultimate | Freehand |
| --- | ---: | ---: |
| Held-back regression checks | 5/5 | 5/5 |
| Exploratory request-handoff checks | 0/2 | 2/2 |
| Metered model responses | 26 | 15 |
| Time from first model request to commit | 234 s | 230 s |
| Estimated worker cost | 24.75¢ | 16.51¢ |

Freehand used **33% less estimated model cost** in this pair. It also updated the running-query bookkeeping so callers join the newer request when a refetch starts just as the previous request settles. Two exploratory checks written after reviewing that change failed on the stock patch and the historical upstream fix. Applying only Freehand's bookkeeping change to the stock patch made both checks pass.

The five held-back checks were set before the run and passed on both candidate patches. The broader suite had the same two existing prefetch failures on both patches and the upstream fix. Both workers committed before hitting provider usage limits, so the comparison scores their patches and measures time to commit. Costs are token-based API equivalents and exclude shared coordination. This is one paired run.

### Checkout test consolidation

A stock Ultimate worker and a Freehand worker received the same request to consolidate 32 checkout quote tests. Both started in fresh worktrees at the same commit and ran GPT-6.1 Sol with high reasoning effort. The original suite covered all production lines and branches and caught all 23 seeded regressions. Both refactors kept those results and changed only the test file.

| Measure | Stock Ultimate | Freehand |
| --- | ---: | ---: |
| Passing tests | 8 | 8 |
| Nonblank test lines | 73 | 73 |
| Seeded regressions caught | 23/23 | 23/23 |
| Production branch coverage | 100% | 100% |
| Model calls | 12 | 7 |
| Worker elapsed time | 78 s | 84 s |
| Estimated worker cost | 8.81¢ | 6.16¢ |

Freehand's estimated worker cost was **30% lower** in this pair. The estimate uses reported uncached input, cached input, and output tokens at the same API rates. It excludes shared coordination and measures neither dollar charges to the ChatGPT subscriptions nor their quota consumption. Both workers ran in parallel on a single synthetic task. The [benchmark fixtures and evaluator](benchmark/README.md) reproduce the quality checks.

A separate live smoke test verified that a Freehand child could read a file, report back to its Ultimate coordinator, and resume the same session for a follow-up.

## First run

Use macOS or Linux with a working Ultimate source clone and its dependencies installed, Node 26, Git 2.54+, and a disposable Git project with an initial commit. Freehand has its own provider and login. Choose an appropriate frontier model in Freehand. The Ultimate model picker entry freehand-local/worker is only a local dispatcher and must never be selected for the main session.

Freehand can run commands with your account privileges without prompting. A worktree separates edits and provides no security boundary. Use a VM or container for untrusted code. Confirm model, data handling and credentials before using work repositories. The adapter never automatically lands a commit. The worker's instructions against pushing are advisory.

```sh
# From the local ultimate-freehand directory
export ULTIMATE_CLONE=/absolute/path/to/ultimate
export PROJECT=/absolute/path/to/disposable-git-repo
# If needed, install Freehand in its own environment
uv tool install --python 3.12 freehand-ai==0.1.5
freehand login
freehand status
node --test test/*.test.mjs
node test/pi-smoke.mjs "$ULTIMATE_CLONE"
node install.mjs "$PROJECT" "$ULTIMATE_CLONE" --check
node install.mjs "$PROJECT" "$ULTIMATE_CLONE"
```

If the Freehand CLI is outside the PATH of the Ultimate server, export ULTIMATE_FREEHAND_BIN as an absolute path before launching both the installer and Ultimate. The installer runs the clone's extension type checker and Freehand version check, then copies only the freehand/ folder to .ultimate/extensions/freehand/. It refuses an existing destination. Open Ultimate on the project and accept the project setup only after reviewing it. No service or separate database is required.

Ask a coordinator to use the subagent tool with this payload. If starting from @ultimate, ask it to open a branch and pass this instruction to the coordinator.

```json
{
  "action": "start",
  "agent": "freehand",
  "model": "freehand-local/worker",
  "isolate": "worktree",
  "background": true,
  "task": "Read README.md and report the documented test command with its line number. Make no changes."
}
```

Look for a child in the sidebar, one freehand_run call and a report. Inspect the child's Documents tab for freehand.session. Use subagent wait or message with the returned child ID. Try a follow-up asking for another line from the same README. Check that the session ID stays the same and that only the new usage is charged. Use stop in the child or subagent stop with its ID to cancel. A parent stop alone leaves normal Ultimate background children running. For edits, inspect the worktree and tests before using Ultimate's normal land or discard flow.

## Optional worker default

For a **fresh install**, append --default-worker to the install command. This also writes .ultimate/agents/worker.md in that project. It shadows the ordinary worker definition, including its prompt and model family. Explicit model or family overrides can defeat a definition pin. Omit them or specify freehand-local/worker. To switch after the opt-in install, use the following only if there is no existing project worker definition.

```sh
mkdir -p "$PROJECT/.ultimate/agents"
( set -C; sed 's/^name: freehand$/name: worker/' freehand/agents/freehand.md > "$PROJECT/.ultimate/agents/worker.md" )
```

To roll back, finish or stop the affected workers. Move the worker override created here out of .ultimate/agents/ first, then move .ultimate/extensions/freehand/ outside the discovery folders. Leave unrelated definitions alone. This preserves Ultimate's transcript and Freehand's separate session data.

See [DESIGN.md](DESIGN.md) for the architecture, recovery behavior, and evaluation plan.
