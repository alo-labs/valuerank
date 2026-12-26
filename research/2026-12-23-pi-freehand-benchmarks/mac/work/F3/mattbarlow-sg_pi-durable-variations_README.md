# Pi FreeHand

`pi-freehand` is [upstream FreeHand](https://github.com/microsoft/FreeHand)'s agent loop on **Pi Durable 1.10.0**: one tool (bash), upstream's prompt, and a `transcript.json` the agent can edit to manage its own context. If the file changes, the agent's version is what gets sent next. The [parity statement](docs/freehand-parity.md) lists what matches upstream, what differs and why. Pi keeps the original records, so a conversation forked before an edit sees the old context and a fork after it sees the edit.

**Breaking change:** sessions made before upstream parity (`native-host-v2` and older) are not opened. Start in a **new or empty session directory**. There is no reader or migration for older sessions; keep older directories and experiment evidence as they are.

## One package, three interfaces

Use Node.js 22.19.0 or newer. Run `npm ci && npm run build` in a checkout; rebuild after pulling source changes. To install locally in another application, run `npm pack` here and `npm install /absolute/path/to/pi-freehand-0.1.0.tgz` there.

| Interface | Entry point |
| --- | --- |
| [Typed ESM library](docs/library.md) | `import { NativeHost, ROOT_CONVERSATION_ID } from 'pi-freehand'` |
| [JSON CLI](docs/native-host-cli.md) | `pi-freehand inspect --session DIR` |
| [Interactive terminal](docs/interactive.md) | `pi-freehand interactive` |

In an npm project use `./node_modules/.bin/pi-freehand` for the local executable. Run `pi-freehand --help` to discover commands. All three interfaces use the same native engine and session format; close one writer before switching to another. Importing the library does not start a terminal.

## Interactive terminal

With Node.js 22.19.0 or later, run `npm ci && npm run build`, then `node dist/cli.js interactive` (installed: `pi-freehand interactive`). Start in a trusted workspace: **Bash runs without approval**. Set your provider credentials in the environment before sending a prompt. Type `/help` for controls, `/model` to choose a model, or Ctrl-D to quit.

See the [terminal guide](docs/interactive.md) for shortcuts, sessions, verification and differences from upstream. Interactive mode is opt-in; the JSON commands below use the same program.

## First session

Requires Node.js 22.19.0 or later (built-in SQLite). From the repository root:

```sh
npm ci && npm run build
node dist/cli.js --help
tmp=$(mktemp -d)
work="$tmp/workspace"
mkdir "$work"
session="$tmp/session"
# jq extracts the new root conversation ID.
root=$(node dist/cli.js init --session "$session" --workspace "$work" --model openai/gpt-6-sol | jq -er .conversationId)
node dist/cli.js inspect --session "$session"
```

`init` returns the root `conversationId`. Choose a model in the installed Pi catalog as `openai/<id>` or `anthropic/<id>`. Inspection does not need a provider key or make a model request. To **request inference**, configure your provider's credentials in the environment and send input to the selected conversation:

```sh
# A real provider can charge for this request. The agent can execute Bash.
node dist/cli.js input --session "$session" --conversation "$root" \
  --request-id first-task --prompt 'Explain the files in this workspace.'
```

The examples in [Historical inspection and forks](docs/native-host-cli.md) show how to capture IDs, inspect an edited transcript, fork from a historical entry, and give the child its own input. They also show how to test with a scripted loopback endpoint and **no live model**. Commands print JSON. The executable installed from `package.json` and `npm start -- …` use the same entry point as `node dist/cli.js`.

## The RLM loop

`--loop rlm` (library: `loop: 'rlm'`) keeps all of FreeHand and replaces its ReAct loop with a [Recursive Language Model](docs/rlm.md): the model's one tool is a Python REPL that holds each message as a variable, has FreeHand's bash as a function, and asks sub-agents from code, so outputs are values and not context. It needs `python3`. The default loop is upstream's.

## Memory, execution and safety

- [The transcript file](docs/native-edit-compiler.md): edit `$FREEHAND_SESSION/transcript.json` in bash. Remove, shorten, reorder or add any item; nothing limits what the agent may write.
- [Persistence and restart](docs/native-edit-writer.md): the file is written before every call and after every turn. A step a stop cut short is done by the next one. One writer process per session; the writer lease is not a distributed lock or a filesystem sandbox.
- [The status line](docs/native-branch-meter.md) and [failed model calls](docs/native-provider-recovery.md): the agent sees upstream's status line after every turn. An edit the API rejects is undone and the agent is told; a failure that cannot be repaired leaves the conversation usable. A fork inherits the history, not the parent's usage or unfinished work.
- Bash runs with your permissions, **without an approval prompt**. Branches share their workspace. A fork does not copy the filesystem, clone an in-flight task or rewind side effects. Use an externally isolated workspace/container for untrusted tasks. Session files and logs may contain sensitive information. An interrupted provider request is not guaranteed exactly-once delivery or billing.

FreeHand has one entry point: `pi-freehand` (the library's `NativeHost`). The package also keeps two plain Pi agents that FreeHand is measured against, `baseline` (four coding tools) and `shell` (bash only), run with `node dist/profile-cli.js`. Neither lets the agent edit its context. The earlier experimental `editable` profile, a second implementation of an editable context, is removed.

## Verification and experiment history

Run `npm run check` for typechecking, tests and a clean build. The tests use Bash and Python 3. Run `npm run check:package` for the [installed consumer check](docs/library.md#package-verification). See the [core behavior comparison](docs/freehand-parity.md) for differences from upstream FreeHand and the [historical operation matrix](experiments/native-parity/README.md) for the first native port. Local transport tests do not establish live-model quality, billing, speed or a performance gain.

Experiments 001 and 002 predate the native backend. Experiment 003 includes both the original comparison and later trials on the native host. The results describe the versions tested.

| Historical experiment | What it measured |
|---|---|
| [001: request overhead](docs/experiment-001.md) | Request-only instructions and tool schemas. The fixture was not a functioning agent. |
| [002: paid coding pilot](docs/experiment-002.md) | Baseline and the earlier FreeHand implementation passed all three small JS repairs; neither needed a context edit. |
| [003: official scientific task](docs/experiment-003.md) | Only upstream passed the first comparison. After request fixes, Pi FreeHand and upstream each passed 3 of 3 trials and baseline passed 2 of 3. All trials used the same task. |
| [Live shell smoke](docs/live-tool-calling.md) | Historical evidence for the shell profile, not a paid test of the native FreeHand host. |

For a separate, opt-in paid coding pilot with the current Astra catalog, the example is `npm run benchmark -- --live --provider openai --model gpt-6.3-astra --max-cost-usd 2`. The cost threshold is not a hard bill cap. It is not part of native verification.

[Upstream FreeHand](https://github.com/microsoft/FreeHand) is the inspiration for agent-controlled context. RLM/REPL inference is not upstream's: it is this package's optional [RLM loop](docs/rlm.md). See the [original design plan](docs/implementation-plan.md) for historical context.

## License

Original contributions are licensed under the [ISC License](LICENSE). See [third-party notices](THIRD_PARTY_NOTICES.md) for FreeHand, Pi and the adapted RLM prompts.
