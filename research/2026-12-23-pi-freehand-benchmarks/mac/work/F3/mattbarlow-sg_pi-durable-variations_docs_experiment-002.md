# Experiment 002 — paired paid coding-task pilot

## Status and scope

The paid pilot on 2026-12-09 compared our Pi Durable baseline with the earlier
FreeHand implementation, before the switch to the native host. Both used
`openai/gpt-6.2-astra` with thinking off. **All six trials passed.**

| Profile | Tasks | Cases | Model dispatches | Tool calls | Elapsed time |
|---|---:|---:|---:|---:|---:|
| Baseline | 3/3 | 72/72 | 13 | 11 | 57.4 s |
| Earlier FreeHand | 3/3 | 72/72 | 11 | 8 | 47.3 s |

There were no context edits, compactions, recoveries, timeouts or incomplete
accounting flags. One run per profile and task cannot establish a speed or cost
advantage. [Experiment 003](experiment-003.md) tested a longer scientific task.

This custom pilot uses three small, self-contained JavaScript repairs. The
baseline runs Pi Durable's coding tools with a short prompt. The upstream Pi
and FreeHand CLIs were outside the scope of this pilot.

| Task | Contract | Cases per trial |
|---|---|---:|
| `ledger` | Idempotent signed-integer aggregation, duplicate conflicts, validation, overflow | 26 |
| `build-order` | Reachable dependencies, deterministic Kahn ordering, cycles/unknown IDs | 21 |
| `csv` | Quoting, escaped quotes, multiline fields, strict separators and syntax errors | 25 |

These tasks can finish in a few requests. They test functionality and overhead;
they do **not** establish whether editable history helps with long-context work.
A single repetition is too small for statistical superiority claims. Test cases
within a task are not independent benchmark tasks.

## Run today

The current runner uses the native host for FreeHand. Listing tasks and
previewing trials need no credentials. For paid runs, set `OPENAI_API_KEY` or
`ANTHROPIC_API_KEY` in the terminal environment. Do not paste keys into chat,
prompts, or repository files. The runner does not search personal credential files.

```bash
npm run benchmark -- --list
npm run benchmark                    # preview; no credentials or inference

# Paid run with unsandboxed tools. Three tasks × two profiles, one repetition.
npm run benchmark -- --live \
  --provider openai --model gpt-6.2-astra \
  --max-cost-usd 2
```

To include the Bash-only shell profile and the [RLM loop](rlm.md), add the
following option. The RLM loop requires `python3`.

```text
--profiles baseline,shell,freehand,rlm
```

Other options: `--tasks ledger,build-order,csv`, `--repetitions 3`, `--seed 42`,
`--thinking off`, `--max-requests 8`, `--max-output-tokens 2048`, `--max-turns 8`,
`--deadline-seconds 180`, and `--out NEW_DIRECTORY`. The output directory's parent
must exist. Existing run directories are never overwritten or resumed. Use the
same model, thinking level and limits when comparing profiles.

Exit codes: **0** all planned trials passed; **1** completed suite with failed
trials; **2** preflight error or suite stopped early. A failed task is useful data,
not a reason to silently rerun it and retain only a successful attempt.

## Limits and cost interpretation

`--live`, provider, model, and an explicit `--max-cost-usd` are required for paid
execution. The model must have nonzero catalog pricing. Defaults per trial:

- **8 model dispatches**, including baseline compaction and FreeHand recovery.
- **2,048 requested maximum output tokens per dispatch**; a smaller existing cap
  is preserved. Provider behavior and thinking-token rules still apply.
- **8 Pi tool rounds** and a **180-second worker deadline**. The parent sends TERM
  after deadline + 10 seconds and KILL five seconds later if needed.
- A three-second, 128 MiB V8-heap grader subprocess; a 256,000-byte candidate file
  limit and bounded grader stdout/stderr.

**The dollar flag is not a hard billing cap.** The wrapper stops before another
model dispatch once accumulated returned costs reach the remaining threshold;
the parent also checks between trials. The current request can overshoot. Costs
may be catalog estimates, failed/interrupted requests can have unreported usage,
and SDK-internal HTTP retries are not separately counted. Use provider-side
spending controls for an actual account limit. No estimate is a billing guarantee.

A missing dispatch finish, API error/abort, damaged journal, or missing worker
report marks accounting incomplete and stops further trials. Partial results are
preserved. Do not interpret zero recorded cost on an interrupted request as free.
A hard-killed session may retain its writer lock until its normal stale timeout;
the runner does not remove locks, replay tools, or reopen it to make more calls.

## Pairing and scoring

Task order is seeded and shuffled. The initial profile order is shuffled, then
rotated between task/repetition groups to counterbalance first/last positions.
Each matched group shares the task prompt, initial file hashes, grading seed,
cases hash, model and limits. Every trial gets a fresh workspace and durable
session. Provider randomness is not seeded. A six-trial run cannot perfectly
balance every ordering effect; provider-side cache state is neither reset nor
controlled, so cache usage is reported rather than assumed equivalent.

The model edits `solution.mjs`; visible examples are conveniences, not the grader.
After the worker exits, the parent snapshots only that regular file (no symlink),
archives its bytes/hash, and copies it to a disposable temporary directory with no
sibling solution dependencies. A child imports the export and receives case
arguments, **not expected answers**. The parent compares values/error types and
checks input mutation. Missing output, wrong exports, hangs, output floods and
`process.exit(0)` do not earn a pass. Changing the visible tests has no scoring effect.

Primary success requires **all cases passing plus a completed, non-interrupted,
non-timeout agent submission with a successful worker exit**. The report also
retains passed/total case counts and operational outcomes. A correct file left by
a timed-out agent is therefore visible as case success, not primary task success.

Do not pool partial, unmatched runs into a claim about profile quality. Examine
matched task/repetition rows and the reasons for missing trials. Report all attempts,
including failures. Aggregate cost per success includes the costs of failed trials;
it is `null` when no task succeeded.

## Artifacts and metrics

Default: `experiments/results/pilot-*/run/` (git-ignored).

- `manifest.json`: exact trial order, task/case hashes and seeds, model catalog
  record, thinking/limits, profile runtime policies, Node/platform, Git revision
  and dirty status, source/compiled-file hashes, lockfile hash.
- `harness-source/`: allowlisted TypeScript, compiled JavaScript, package/lock and
  TypeScript configuration snapshots. No `.env`, `.git`, or personal auth files.
- Each trial: initial workspace, `job.json`, durable `session/`, full Bash logs,
  `dispatches.jsonl`, runtime/worker logs, `worker-result.json`, immutable
  `transcript.json` and `inspection.json` when available, `graded-solution.mjs`,
  and detailed `grade.json` with cases/expected/actual values.
- `rows.jsonl`: appended after each graded trial, including pass, case counts,
  elapsed worker time, model dispatches, token/cache counters, costs/provenance,
  estimated peak effective context, tool counts, accepted/rejected context edits,
  revisions, compactions and provider-recovery evidence.
- `summary.json` and `summary.md`: per-profile success, tokens/cache, cost,
  cost per success and suite stopping reason. Abrupt termination can leave only
  the manifest, journals and earlier rows; no result is fabricated for missing work.

`inputTokens` is the SDK's noncached input counter; cache-read and cache-write
counters are separate. `totalTokens` is the SDK total. `costEstimated` means at
least one response lacked provider-reported cost. Context size is the same
explicit characters/4 + image heuristic used by the meter, **not a tokenizer**.
Elapsed time includes worker startup/shutdown but excludes grading and initial
artifact setup. Tool/edit counts require an available committed transcript;
check `transcriptAvailable` before treating zeros as evidence of no activity.

The baseline uses automatic compaction. The shell profile exposes only Bash.
The native FreeHand host runs either the default Bash loop (`freehand`) or
a Python REPL with Bash and sub-agent calls (`rlm`). The benchmark applies
the same outer dispatch limit to all four profiles.

## Execution boundaries

**This is not a sandbox.** Model tools run with your user permissions; use an
externally provisioned container/VM for untrusted work. The CLI sends only the
selected API-key environment variable to each worker, which captures it for the
provider and removes it before starting Bash. Graders receive a small environment
allowlist without provider keys. This prevents ordinary environment inheritance,
not same-user filesystem or process inspection.

Task prompts restrict task work to the workspace while permitting a context file
explicitly supplied by the harness. Grading cases/evaluator live outside the
workspace, but are not secure against a malicious shell agent. Candidate code
also has your OS permissions in its grader process. Detached subprocesses can
outlive the worker or grader. Time/heap/output controls are not filesystem,
network or total-process-memory isolation. Logs and session files may contain
sensitive data; review before sharing. The harness source snapshots reproduce
our code, not the machine, provider backend, or every transitive native dependency.
