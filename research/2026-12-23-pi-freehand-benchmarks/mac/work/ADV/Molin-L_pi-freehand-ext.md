# freehand-ext

A [pi](https://pi.dev) extension that brings the [FreeHand](https://github.com/microsoft/FreeHand) minimal-harness design to pi, without replacing pi.

> **Status:** M2 implemented: the mode switch, the minimal prompt, the `bash` tool with timeout, detached jobs and output cap, the meter, `context_edit`, the overflow policy and the per-turn run log. See [docs/PRD.md](docs/PRD.md) for requirements.

## Why

Most harnesses make decisions for the model: the prompt sets the method, fixed timeouts set how commands run, and compaction decides what the model keeps. The [FreeHand paper](https://arxiv.org/abs/2612.02442) reports that frontier models do better with fewer presets: a mean gain of 5.1 points at 49% lower cost across 11 settings. freehand-ext adds that behavior to pi as one extension, so pi, its sessions and the pi RPC contract stay as they are.

## What it does (when the mode is on)

- **Minimal system prompt.** A runtime description of at most 250 words, with no method or workflow. The prompt plus tool schemas is at most 600 tokens.
- **Two tools only:** `bash` and `context_edit`. All other tools are removed.
- **`bash`** takes a timeout that the model sets (with a hard ceiling), a `detach` flag for background jobs, and an output cap that writes the full output to a file.
- **`context_edit`** lets the model `omit`, `replace` or `restore` context entries through pi context edits. Raw history stays on disk, and tool call/result pairs stay valid.
- **Meter.** One `[harness]` line after each turn, in the FreeHand format: turn, context size and window, total input (cached) and output tokens, cost and elapsed time. It then lists the running jobs and the largest entries with their ids.
- **No automatic compaction.** An overflow policy (`compact` or `fail`) applies only on a hard overflow.
- **Run log.** One JSONL record per turn, for A/B evaluation.

When the mode is off, the extension has no effect. Provider requests are byte-identical to pi without it.

## Requirements

- pi 1.0.0 or later (tested with 1.0.0)
- Providers: Anthropic, OpenAI
- Frontier models only. Lower-tier models should keep the default pi setup.

> **Safety:** the extension adds no sandbox. With the mode on, the model runs any shell command through `bash`, and detached jobs keep running until the session ends. Use it only in sandboxes or trusted folders.

## Install

```sh
pi install npm:pi-freehand-ext
```

## Mode switch

The mode is off by default. Four sources set it; the first one that is set wins:

1. **Slash command** in the session: `/freehand on`, `/freehand off`, `/freehand status`. A change applies from the next provider request.
2. **CLI flag:** `pi --freehand on` or `pi --freehand off`.
3. **Project settings:** `"freehand": {"mode": "on"}` in `<project>/.pi/settings.json`. pi reads project settings only for a trusted project (for example with `--approve`).
4. **Global settings:** `"freehand": {"mode": "on"}` in `~/.pi/agent/settings.json` (or `$PI_CODING_AGENT_DIR/settings.json`).

An unattended runner selects the mode for each run through the settings key or the flag. Each mode change, and the initial mode when it is on, is written to the run log as a `mode` record.

**Switching off mid-session.** `/freehand off` restores the tool set that was active before the mode turned on and pi's own system prompt, and the meter stops. pi cannot unregister a tool, so our `bash` stays in place of the built-in `bash` for the rest of the session. pi's default prompt then no longer lists `bash`, because our tool has no prompt snippet. Start a new session to get the built-in `bash` back.

## context_edit

Arguments: `id` (a pi session entry id, as the meter or an omit stub shows it), `op` (`omit`, `replace` or `restore`) and, for `replace`, `text`. Edits are queued during the turn and written as pi `context_edit` entries at the end of the turn, so they apply from the next provider request. The session file keeps the raw history; there is no undo, and the latest edit for an entry wins.

- `omit` on a tool result replaces it with a one-line stub: `[omitted <id>: <tool> result, <n> tokens; context_edit restore <id> brings it back]`.
- `omit` on an assistant message removes the message, its tool calls and all their results together, so every tool call keeps its result.
- `replace` sets new text. It is refused on an assistant message that holds tool calls, because the result would lose its call.
- `restore` writes the original content back from the session file (for an assistant message, together with its tool results).
- The system prompt and the first user message (the task) cannot be edited; the call returns an error and nothing changes.

## Compaction and the overflow policy

With the mode on, pi's threshold compaction is cancelled: the model manages its context with `context_edit`. A manual `/compact` works as usual. On a hard overflow (the provider rejects the request, or reports more input than the window), `overflow_policy` applies:

- `compact` (default): pi compacts once. An `overflow` record goes to the run log, the next turn record counts it, and the next meter ends with `overflow compact`.
- `fail`: no compaction. An `overflow` record with `policy: "fail"` is written, the run stops with an error and the exit code is 1. In the TUI and RPC modes the extension asks pi to shut down (`ctx.shutdown()`). In print (`pi -p`) and JSON modes pi has no shutdown hook for extensions, so the extension stops detached jobs, prints the error to stderr and exits the process with code 1; later prompts are not sent.

## Run log

While the mode is on, the extension appends JSONL records to `<session folder>/<session-id>.freehand.jsonl`, next to the pi session file, or to `<log_path>/<session-id>.freehand.jsonl` when `log_path` is set. A session without a session file (for example `--no-session`) and without `log_path` writes no run log; the extension says so once.

- `turn`, one per turn: `ts, session_id, turn, provider, model, input_tokens, output_tokens, cached_tokens, cache_write_tokens, cost_usd, context_tokens, edits, edit_tokens_removed, timeouts, jobs_started, jobs_running, overflows`. Counters are per turn.
- `mode`, one per mode change: `from`, `to` and `source` (`command`, `flag`, `project`, `global` or `default`).
- `overflow`, one per hard overflow: `policy` (`compact` or `fail`).

`scripts/ab-report.ts` turns these logs and the task results into the A/B metrics table; see [docs/EVAL.md](docs/EVAL.md).

## Configuration

All keys go in a `freehand` object in pi's `settings.json`. Project settings override global settings.

```json
{ "freehand": { "mode": "on", "timeout_ceiling_s": 600 } }
```

| Key | Default | Meaning |
| --- | --- | --- |
| `mode` | `off` | `on` or `off` |
| `prompt_file` | bundled | Path to the runtime description |
| `timeout_default_s` | `120` | Timeout for a foreground bash call when the model gives none, or gives zero or less |
| `timeout_ceiling_s` | `3600` | Hard limit for one foreground bash call |
| `output_cap_bytes` | `32768` | Output kept in a bash result |
| `meter_top_n` | `5` | Largest entries listed in the meter |
| `overflow_policy` | `compact` | `compact` or `fail` |
| `log_path` | session folder | Directory of the JSONL run log `<session-id>.freehand.jsonl`. Without a session file and without `log_path`, no run log is written. |

## Evaluation

The decision to make it a default depends on an A/B test (default pi vs. freehand-ext, same model, same tasks) on 30 to 50 milestone tasks, not on the paper's numbers. Arm B is adopted for a model if its pass rate is at most 2 points lower and its cost is at most 0.8× arm A.

## References

- [microsoft/FreeHand](https://github.com/microsoft/FreeHand)
- [FreeHand paper, arXiv 2612.02442](https://arxiv.org/abs/2612.02442)
