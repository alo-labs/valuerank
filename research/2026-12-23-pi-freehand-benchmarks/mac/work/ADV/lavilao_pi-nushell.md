# pi-nushell

**Nushell mode for [pi](https://pi.dev): a `nushell` tool instead of `bash`, a ~140-word prompt, and a meter that also counts the pi runs the model starts on its own.**

This is [pi-freehand](https://github.com/seandavi/pi-freehand) with the shell swapped out. Freehand mode gives the
model one shell and a meter and lets it decide everything else; here the shell is
[Nushell](https://www.nushell.sh) rather than bash, so pipelines carry structured data instead of text.

```bash
pi --nushell                                   # interactive, Nushell mode
pi --nushell -p "count the .ts files in src/"   # headless; ends stdout with a usage marker
PI_NUSHELL=1 pi                                # same as --nushell; inherited by child processes
```

## Install

```bash
# As a pi package, tracked from main
pi install git:github.com/lavilao/pi-nushell

# From a clone, linked so edits take effect on the next start or /reload
git clone https://github.com/lavilao/pi-nushell ~/Projects/pi-nushell
ln -sfn ~/Projects/pi-nushell ~/.pi/agent/extensions/pi-nushell

# Or for one run only, without installing (children will not load it)
pi -e ~/Projects/pi-nushell/src/index.ts --nushell
```

`nu` must be on `PATH`; set `PI_NUSHELL_BIN` to point elsewhere and `PI_NUSHELL_ARGS` for extra flags (for example
`PI_NUSHELL_ARGS='--no-config-file'` for a deterministic shell with your interactive configs left out).

Installed, it does nothing until you turn it on. Unlike `--freehand`, the `nushell` tool is only registered when the
mode is on, so plain pi runs are untouched.

## What changes

|               | pi (default)                                              | pi with `--nushell`                                                                        |
| ------------- | --------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| System prompt | pi's full prompt: tool guides, guidelines, docs pointers   | the Freehand runtime description, adapted, plus one sentence on Nushell syntax             |
| Tools         | `read`, `bash`, `edit`, `write` by default, plus extensions | one `nushell` tool, plus your MCP servers; file tools are gone unless the mask keeps them    |
| Shell         | `bash -c`, model-set timeouts                              | `nu -c`, model-set timeouts, whole process group killed on timeout or Ctrl-C                |
| Feedback      | none in the transcript                                     | a meter line after every turn: turn, context, tokens and cache share, cost, budget, elapsed |
| Sub-agents    | through extensions                                         | `pi -p "…"` from nushell; usage comes back up and is counted, at any depth                   |
| Budget        | none                                                       | optional dollar and token budgets, reported or enforced, shared with children               |

Everything else is still pi: sessions, `/model`, themes, the footer, `/session` totals, compaction settings and your
other extensions' UI.

## Tools

The mode is a **mask over pi's tool selection**: before each prompt, every active tool the mask does not keep is
deactivated. It never activates a tool.

By default the mask keeps `nushell` and MCP: tools named `mcp__*`, the MCP resource tools, and `codemode` and
`tool_search`, which is how pi reaches MCP servers that are not declared directly. Without MCP servers that is
`nushell` alone.

| Run                                                   | The model gets                                                    |
| ----------------------------------------------------- | ----------------------------------------------------------------- |
| `pi --nushell`, no MCP servers                         | `nushell`                                                         |
| `PI_NUSHELL_TOOLS=+read,+edit pi --nushell`            | the default, plus pi's `read` and `edit`                          |
| `PI_NUSHELL_TOOLS=nushell pi --nushell`                | `nushell` only, whatever is configured                            |
| `PI_NUSHELL_TOOLS='*' pi --nushell`                    | pi's own selection, untouched: only the prompt and the meter change |

A list of only `+name` entries adds to the default, as in pi's `defaultTools`; any other list replaces it.

The tool takes `command` (the Nushell script) and an optional `timeout` in seconds (default `PI_NUSHELL_TIMEOUT`, or
120). Output is capped to the last 100k characters and streamed to the TUI while the command runs.

## Nested runs and usage roll-up

1. **Down, at spawn.** The shell tool copies `process.env`, so a child inherits `PI_NUSHELL=1`,
   `PI_NUSHELL_DEPTH=<parent depth + 1>` and whatever is left of each budget.
2. **Up, through shell output.** A child in print mode (`pi -p`) appends one line to stdout after its final answer:

   ```text
   [nushell:usage] {"v":1,"id":"…","provider":"anthropic","model":"claude-haiku-5-5","turns":2,"depth":1,"complete":true,…}
   ```

   It also writes a partial marker to stderr after every turn, so a killed child still reports what it spent.
3. **Counted once.** The parent keeps the newest report per child `id`, adds only what is new, hides the marker lines
   from the model, and replaces them with one line per child (`[child run] 10.2k tokens · $0.00 · 2 turns`).
4. **Visible to you.** Child usage is recorded with `pi.appendUsage({ kind: "nushell-child" })`, so pi's footer and
   `/session` totals include it.

## Configuration

Everything is set through the environment, so it reaches child processes without extra plumbing.

| Variable                           | Default      | Meaning                                                                                     |
| ---------------------------------- | ------------ | ------------------------------------------------------------------------------------------- |
| `PI_NUSHELL=1`                     | unset        | Turn the mode on. `--nushell` sets it, so children inherit the mode.                         |
| `PI_NUSHELL_TOOLS`                 | nushell + MCP | The tools the mask keeps: names or `*` patterns, comma-separated.                          |
| `PI_NUSHELL_BIN`                   | `nu`         | The nushell binary to run.                                                                   |
| `PI_NUSHELL_ARGS`                  | none         | Extra arguments before `-c`, e.g. `--no-config-file`.                                        |
| `PI_NUSHELL_TIMEOUT`               | `120`        | Default seconds per command when the model does not ask for another.                          |
| `PI_NUSHELL_DEPTH`                 | `0`          | Set by the parent for each child; you normally leave it alone.                                |
| `PI_NUSHELL_MAX_DEPTH`             | unset        | A process deeper than this refuses every tool call. `1` allows one level of children.          |
| `PI_NUSHELL_BUDGET_USD`            | unset        | Dollar budget. The meter shows what is left; children receive what is left.                   |
| `PI_NUSHELL_BUDGET_TOKENS`         | unset        | Token budget, handled the same way.                                                          |
| `PI_NUSHELL_BUDGET_HARD=1`         | unset        | Refuse tool calls once either budget is spent.                                                |
| `PI_NUSHELL_PRICE_AS=provider/id`  | unset        | Price models that report tokens but no dollars at this catalog model's rates, shown as `≈`.   |

## Differences from pi-freehand

- **The shell.** `bash` is replaced by a `nushell` tool that runs `nu -c`, with the same timeout, streaming and
  process-group-kill behavior. The default mask keeps `nushell` instead of `bash`, and the environment prefix is
  `PI_NUSHELL_*`. The tool is only registered when the mode is on.
- **How child usage reaches pi.** pi-freehand calls `pi.appendUsage({…})` in its `tool_result` handler. That method
  does not exist in every build (Pi-Bolt, for example), where it throws `pi.appendUsage is not a function` and the
  meter line for that turn is lost. This version returns the child's usage as `usage` on the tool result instead,
  which is the documented way and works in both.

## Security

Nushell mode removes guardrails on purpose.

- The model runs shell commands **with your permissions**: your files, network, credentials and environment.
- Nushell is not a safety layer. `rm -rf` is one `^rm -rf` away, and `open`/`save` reach any file you can.
- Your MCP servers stay reachable by default. `PI_NUSHELL_TOOLS=nushell` or `--no-mcp` leaves only the shell.
- Children inherit the mode **and** your environment, including API keys. Bound that with `PI_NUSHELL_MAX_DEPTH` and
  `PI_NUSHELL_BUDGET_HARD=1`.
- Budgets are checked before each tool call, not during a model response, and a child only learns of the budget at
  spawn: expect to overshoot by up to one turn per running process.
- Markers are parsed from command output, so a command could print a forged marker and inflate the meter.

> [!IMPORTANT]
> Like Freehand itself, this mode is for high-end frontier models. It takes away the prompt guidance and the
> specialized tools smaller models lean on.

## Credits

- [pi-freehand](https://github.com/seandavi/pi-freehand) by Sean Davis (MIT): the design and most of this code. The
  meter, the marker roll-up, the tool mask, the budgets and the prompt all come from it; this repository changes the
  shell, the environment prefix and the prompt's tool line.
- [Freehand](https://github.com/microsoft/FreeHand) by Microsoft Research (MIT): the idea, the prompt, the paper
  ([arXiv 2612.02442](https://arxiv.org/abs/2612.02442)).
- [Nushell](https://www.nushell.sh) (MIT): the shell.

Not affiliated with or endorsed by Microsoft, the pi authors, or the pi-freehand author.
