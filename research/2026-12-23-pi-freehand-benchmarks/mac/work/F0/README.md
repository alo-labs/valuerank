<h1 align="center">pi-freehand</h1>

<p align="center"><b>A Freehand mode for <a href="https://pi.dev">pi</a>: bash and your MCP servers, a 130-word prompt, and a meter that also counts the pi runs the model starts on its own.</b></p>

<p align="center">
  <a href="https://github.com/seandavi/pi-freehand/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/seandavi/pi-freehand/actions/workflows/ci.yml/badge.svg"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-3A78FF"></a>
  <a href="https://pi.dev/packages"><img alt="pi package" src="https://img.shields.io/badge/pi-package-0B0B0C"></a>
  <a href="https://microsoft.github.io/FreeHand/"><img alt="Freehand project page" src="https://img.shields.io/badge/inspired_by-Freehand-FF8A2A"></a>
  <a href="https://arxiv.org/abs/2612.02442"><img alt="arXiv 2612.02442" src="https://img.shields.io/badge/arXiv-2612.02442-FF4A4A?logo=arxiv&logoColor=white"></a>
</p>

<p align="center">
  <a href="#install">Install</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#what-changes">What changes</a> ·
  <a href="#tools">Tools</a> ·
  <a href="#nested-runs-and-usage-roll-up">Nested runs</a> ·
  <a href="#configuration">Configuration</a> ·
  <a href="#security">Security</a> ·
  <a href="#contributing">Contributing</a>
</p>

---

[Freehand](https://github.com/microsoft/FreeHand) (Microsoft Research) is an agent harness built on one rule:
**give the model a shell, its own memory, and a meter, and let it decide everything else.** Its paper,
[_Freehand: The Bitter Lesson Comes to Agent Harnesses_](https://arxiv.org/abs/2612.02442), reports that with frontier
models this beats harnesses that ship long prompts and dozens of tools, on score and on cost.

`pi-freehand` brings that setup to pi as an extension you can switch on per run. It keeps the **shell** and the
**meter**, lets your [MCP servers](#tools) through, and leaves out Freehand's editable transcript (the model pruning its own context), partly to keep the
prompt cache intact; see [Why no memory editing](#why-no-memory-editing).

<p align="center">
  <a href="https://microsoft.github.io/FreeHand/">
    <img src="https://raw.githubusercontent.com/microsoft/FreeHand/main/docs/assets/harness-overview.png" width="900"
         alt="Left: mainstream harnesses (Codex, Claude Code, Gemini CLI, OpenCode, Pi) give the model detailed instructions, 20+ preset tools, runtime reminders and auto-compaction at a fixed threshold. Right: Freehand gives it a runtime description of under 200 words and one bash tool with model-set timeouts, and the model prunes its own history.">
  </a>
  <br>
  <sub>Figure from <a href="https://github.com/microsoft/FreeHand">microsoft/FreeHand</a> (MIT, © Microsoft Corporation). pi-freehand turns pi from the left side into most of the right side.</sub>
</p>

> [!IMPORTANT]
> **Use it only with high-end frontier models** (for example Claude Opus 5.5, GPT-6-astra or Gemini 4 Carbon).
> Freehand mode takes away the prompt guidance and the specialized tools that smaller models lean on, and leaves
> every decision to the model. In the Freehand paper, conventional harnesses beat it with lower-tier models such as
> Claude Sonnet 5.5 and GPT-6 Sol, and the same should be expected here. For any other model, run pi without
> `--freehand`.

## Install

pi-freehand is a [pi package](https://pi.dev/packages) with one extension. Install it **globally** so pi processes
that the model starts through bash load it too; that is what makes [usage roll-up](#nested-runs-and-usage-roll-up)
work.

```bash
# From npm
pi install npm:@seandavi/pi-freehand

# Or from GitHub, tracking main
pi install git:github.com/seandavi/pi-freehand

# Or from a clone, linked so edits take effect on the next start or /reload
git clone https://github.com/seandavi/pi-freehand ~/Documents/git/pi-freehand
cd ~/Documents/git/pi-freehand && just link   # ln -s . ~/.pi/agent/extensions/pi-freehand

# Or for one run only, without installing (children will not load it)
pi -e ~/Documents/git/pi-freehand/src/index.ts --freehand
```

Installed, it does nothing until you turn it on. Requires pi ≥ 1.8 and Node ≥ 22.19.

> [!NOTE]
> The unscoped npm package [`pi-freehand`](https://www.npmjs.com/package/pi-freehand) is a different, independent
> Freehand port by [@xiyanzhou](https://github.com/xiyanzhou/pi-freehand), which implements the editable
> transcript. Both register `--freehand`, so install one or the other, not both.

## Quick start

```bash
pi --freehand                                   # interactive, Freehand mode
pi --freehand -p "make the failing test pass"   # headless; ends stdout with a usage marker
PI_FREEHAND=1 pi                                # same as --freehand; inherited by child processes

# A budget the meter counts down, passed on to any pi the model starts
PI_FREEHAND_BUDGET_USD=5 pi --freehand

# ...and enforced: tool calls are refused once it is spent
PI_FREEHAND_BUDGET_USD=5 PI_FREEHAND_BUDGET_HARD=1 pi --freehand

# Tools: bash and MCP by default; add to that, or replace it
PI_FREEHAND_TOOLS=+read,+edit pi --freehand     # the default, plus two of pi's file tools
PI_FREEHAND_TOOLS=bash pi --freehand            # bash and nothing else
```

After each turn, the model sees one line on its last tool result:

```text
[meter] turn 7 · ctx 41.2k/200.0k · tokens 233.0k (81% cached) · $0.62 (self $0.41, 2 child runs) · budget $4.38 left · 3m10s
```

## What changes

|               | pi (default)                                                         | pi with `--freehand`                                                                                 |
| ------------- | -------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------- |
| System prompt | pi's full prompt: tool guides, guidelines, docs pointers             | Freehand's runtime description, adapted (about 130 words), in place of pi's preamble and tool guides |
| Tools         | `read`, `bash`, `edit`, `write` by default, plus any extension tools | `bash` and your MCP servers; the model sets its own timeouts and builds whatever else it needs       |
| Feedback      | none in the transcript                                               | a meter line after every turn: turn, context, tokens and cache share, cost, budget, elapsed, depth   |
| Sub-agents    | through extensions                                                   | `pi -p "…"` from bash; usage comes back up and is counted, at any depth                              |
| Budget        | none                                                                 | optional dollar and token budgets, reported or enforced, shared with children                        |

Everything else is still pi: sessions, `/model`, themes, the footer, `/session` totals, compaction settings and
your other extensions' UI. The mode changes what the **model** sees, not what you see.

The prompt replaces only pi's preamble (and with it pi's tool list, rules and docs pointers, and any `SYSTEM.md` or
`--system-prompt`). pi still adds the rest: `AGENTS.md`, your skills, the working directory, `APPEND_SYSTEM.md`, and
sections from other extensions such as the list of MCP servers.

## Tools

Freehand mode is a **mask over pi's tool selection**. pi decides which tools exist and how they reach the model;
before each prompt, pi-freehand deactivates every active tool the mask does not keep. It never activates one.

By default the mask keeps `bash` and MCP: tools named `mcp__*`, the MCP resource tools, and `codemode` and
`tool_search`, which are how pi reaches MCP servers that are not declared directly. Without MCP servers that is
`bash` alone.

| Run                                                   | The model gets                                                          |
| ----------------------------------------------------- | ----------------------------------------------------------------------- |
| `pi --freehand`, no MCP servers                       | `bash`                                                                  |
| `pi --freehand`, MCP servers in `mcp.json`            | `bash`, plus each server the way its `exposure` says (see below)        |
| `PI_FREEHAND_TOOLS=bash pi --freehand`                | `bash` only, whatever is configured                                     |
| `PI_FREEHAND_TOOLS=+read,+web_* pi --freehand`        | the default, plus `read` and every active tool whose name starts `web_` |
| `PI_FREEHAND_TOOLS='bash,mcp__docs__*' pi --freehand` | `bash` and the `docs` server's tools, if its exposure is `direct`       |
| `PI_FREEHAND_TOOLS='*' pi --freehand`                 | pi's own selection, untouched: only the prompt and the meter change     |

`PI_FREEHAND_TOOLS` is a comma-separated list of tool names, where `*` matches any characters. A list of only
`+name` entries adds to the default, as in pi's `defaultTools`; any other list replaces it. Like the other settings
it is an environment variable, so the pi runs the model starts get the same mask.

Because the mask only narrows, pi's own settings keep working and keep the last word:

- **To offer a tool pi does not activate by default**, turn it on in pi and keep it in the mask:
  `PI_FREEHAND_TOOLS=+grep pi --freehand --tools +grep`, or add it to `defaultTools`.
- **`--tools`, `--exclude-tools` and `--no-mcp`** work as in plain pi. The mask cannot bring back what they remove.
- **How an MCP server reaches the model** is its
  [`exposure`](https://pi.dev/docs/latest/mcp#control-tool-exposure) in `mcp.json`. With pi's default, `codemode`,
  the model gets the `codemode` tool and calls the server's tools from scripts; pi lists the server in the prompt.
  Set `"exposure": "direct"` to have its tools declared like `bash`. In Freehand mode a codemode script can call
  `bash` and MCP tools, and nothing the mask removed.

A server that is still connecting when a prompt starts registers its tools after the mask has run. Tools outside
the mask are then removed from the next turn on, and a call to one in the meantime is refused. To keep a server out
from the first request, use `--no-mcp`, `--exclude-tools` or `"enabled": false`.

## Nested runs and usage roll-up

In Freehand there are no subagent tools. If the model wants a helper, it runs another agent from the shell. That
works in pi too, but by default the parent has no idea what the child spent. pi-freehand closes that loop:

<p align="center">
  <img src="docs/assets/rollup.svg" width="860" alt="A parent pi at depth 0 runs pi -p through bash, which may run another. Environment flows down at spawn: PI_FREEHAND=1, depth plus one, and the budget left. Each child prints a [freehand:usage] marker that flows back up through bash output; the parent swaps it for a one-line summary, adds it to its meter, and records it in pi's usage totals.">
</p>

1. **Down, at spawn.** The bash tool copies `process.env`. The parent sets `PI_FREEHAND=1`,
   `PI_FREEHAND_DEPTH=<its depth + 1>` and whatever is left of each budget, so a child starts in the same mode,
   knows its depth and gets the remaining budget.
2. **Up, through bash output.** A child in print mode (`pi -p`) appends one line to stdout after its final answer:

   ```text
   [freehand:usage] {"v":1,"id":"…","provider":"anthropic","model":"claude-haiku-5-5","turns":2,"depth":1,"complete":true,"input":10,"output":171,"cacheRead":6863,"cacheWrite":3118,"tokens":10162,"cost":0.00054,"costMode":"known"}
   ```

   It also writes a partial (`"complete":false`) marker to **stderr after every turn**. pi's bash tool kills a
   timed-out command with SIGKILL, so no exit hook runs; the last partial line is what the parent keeps. On SIGTERM,
   errors and other early exits, a final partial marker is written on shutdown.
3. **Counted once.** The parent finds marker lines in bash output, keeps the newest report per child `id` (a
   complete report beats a partial one), and adds only what is new since that child's last report. Markers are
   removed from what the model sees and replaced with one line per child:

   ```text
   [child run] 10.2k tokens · $0.00 · 2 turns
   [child run (cut short)] 48.0k tokens · $0.31 · 9 turns
   ```

4. **Visible to you.** Child usage is recorded with `pi.appendUsage({ kind: "freehand-child" })`, so it shows in
   pi's footer and `/session` totals, not just in the model's meter.

Each report carries the child's own usage **plus everything its children reported**, so totals roll up through any
depth without double counting.

## Configuration

Everything is set through the environment, so it reaches child processes without extra plumbing.

| Variable                           | Default      | Meaning                                                                                                                                                        |
| ---------------------------------- | ------------ | -------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `PI_FREEHAND=1`                    | unset        | Turn the mode on. `--freehand` sets it, so children inherit the mode.                                                                                          |
| `PI_FREEHAND_TOOLS`                | bash and MCP | The tools the mask keeps: names or `*` patterns, comma-separated. Only `+name` entries: added to the default. See [Tools](#tools).                             |
| `PI_FREEHAND_DEPTH`                | `0`          | Set by the parent for each child; you normally leave it alone.                                                                                                 |
| `PI_FREEHAND_MAX_DEPTH`            | unset        | A process deeper than this refuses every tool call. `1` allows one level of children.                                                                          |
| `PI_FREEHAND_BUDGET_USD`           | unset        | Dollar budget. The meter shows what is left; children receive what is left.                                                                                    |
| `PI_FREEHAND_BUDGET_TOKENS`        | unset        | Token budget (reported `totalTokens`), handled the same way.                                                                                                   |
| `PI_FREEHAND_BUDGET_HARD=1`        | unset        | Refuse tool calls once either budget is spent. Without it, budgets are only reported.                                                                          |
| `PI_FREEHAND_PRICE_AS=provider/id` | unset        | Price models that report tokens but no dollars (zero catalog rates, e.g. a subscription bridge) at this catalog model's rates. Shown as an estimate: `≈$0.42`. |

### How cost is worked out

For each assistant message, in order:

1. the cost the provider reported;
2. otherwise the model's catalog rates, as pi itself does;
3. otherwise, if `PI_FREEHAND_PRICE_AS` names a known model, its rates, marked **estimated** (`≈`);
4. otherwise **unknown** (`cost n/a`). With an unknown cost a dollar budget cannot be tracked, so it shows
   `budget $? left` and is not passed to children.

Unknown beats estimated beats known: one unknown child makes the total unknown.

## Differences from Freehand

|                                     | [Freehand](https://github.com/microsoft/FreeHand)                                     | pi-freehand                                                                                                                                                                                            |
| ----------------------------------- | ------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Prompt                              | [`prompt.md`](https://github.com/microsoft/FreeHand/blob/main/src/freehand/prompt.md) | The same text, minus the editable-context paragraph; the tool line names the tools kept, and the meter sentence mentions the budget when one is set                                                    |
| One `bash` tool, model-set timeouts | yes                                                                                   | `bash` (pi's takes an optional `timeout`), plus MCP servers unless `PI_FREEHAND_TOOLS=bash`                                                                                                            |
| Meter                               | after every turn                                                                      | after every turn, plus child runs, budget and depth                                                                                                                                                    |
| Context                             | the model edits its own transcript file                                               | **left out** (append-only history, [see below](#why-no-memory-editing)); pi's compaction applies. To match Freehand's default, set `"compaction": { "enabled": false }` in `~/.pi/agent/settings.json` |
| Nested agents                       | whatever the model runs                                                               | the same, with usage, budget and depth carried across process boundaries                                                                                                                               |
| Interfaces                          | Freehand's terminal, web and desktop apps                                             | pi's: TUI, print mode, JSON/RPC, and whatever else pi runs in                                                                                                                                          |

### Why no memory editing

Freehand lets the model rewrite its own transcript. pi-freehand deliberately keeps history append-only, and the
prompt cache is a large part of why. Providers cache the prompt as a prefix: each turn that only appends re-reads the
earlier conversation from cache, at a fraction of the input price (5% for Claude Opus 5.5 and Sonnet 5.5, 10% for Haiku 5.5, in pi's catalog). An
edit anywhere in the transcript changes the prefix from that point on, so the next request misses the cache for
everything after the edit and pays to write it to cache again, at 1.25× the input price. In long runs most prompt tokens are cache reads (the
meter's `% cached`), so a model that tidies its context often can easily spend more on lost cache than it saves in
context. Freehand's paper reports that its runs still came out cheaper overall; whether that holds for pi and the
models you use is an open question, and the meter is there to measure it. Editing may come later as an opt-in.

Freehand's authors note it pays off **only with frontier models**; with smaller models, a conventional harness did
better in their tests. Treat that as a requirement here too: see the note under [Install](#install).

## Security

Freehand mode removes guardrails on purpose. Read this before you turn it on.

- The model runs shell commands **with your permissions**: your files, network, credentials and environment.
- Your MCP servers stay reachable by default, with whatever access they have. `PI_FREEHAND_TOOLS=bash` or `--no-mcp`
  leaves only bash.
- Children inherit the mode **and** your environment, including any API keys. Set `PI_FREEHAND_MAX_DEPTH` to bound
  how deep that goes, and `PI_FREEHAND_BUDGET_HARD=1` with a budget to bound what it spends.
- Budgets are checked before each tool call, not during a model response, and a child only learns of the budget at
  spawn. Expect to overshoot by up to one turn per running process.
- Markers are parsed from command output. A command could print a forged marker and inflate the meter; it cannot
  reduce what was really spent, which pi's own accounting still records.
- For code or repositories you do not trust, run pi in a container or VM. Freehand's
  [container guide](https://github.com/microsoft/FreeHand/blob/main/docs/container.md) applies to pi as well.

To report a vulnerability, see [SECURITY.md](SECURITY.md).

## Development

```bash
git clone https://github.com/seandavi/pi-freehand && cd pi-freehand
npm ci
just check      # typecheck (tsc), lint and format (Biome), tests (Vitest): what CI runs
just coverage
just link       # use this checkout in every pi process
just smoke anthropic/claude-haiku-5-5   # live parent → child run; spends a fraction of a cent
```

No `just`? Use `npm run check`, `npm run typecheck`, `npm run lint`, `npm test`.

```text
src/
  index.ts      the extension: per-process state and pi event wiring
  config.ts     environment → settings, and the tool mask's patterns
  tally.ts      usage arithmetic and formatting
  pricing.ts    one assistant message → a priced tally
  marker.ts     the [freehand:usage] line: format, parse, dedupe, summarize
  meter.ts      the [meter] line
  prompt.ts     the system prompt (adapted from Freehand)
test/
  units.test.ts       each pure module
  extension.test.ts   the extension driven through a fake pi (test/fake-pi.ts)
scripts/smoke.sh      a real model, a real parent and child, checked end to end
```

Everything except `index.ts` is pure and has no state, so most behavior is tested without pi. `extension.test.ts`
fires pi's events at the real extension and checks what it returns, writes to stderr, and records with
`appendUsage`. The smoke test is not run in CI because it needs model credentials.

## Contributing

Contributions are welcome: bug reports, docs fixes, tests, and features. The short version:

- **Open an issue first** for anything beyond a small fix, so we can agree on the approach before you write it.
  Use the [issue templates](https://github.com/seandavi/pi-freehand/issues/new/choose).
- **One change per pull request**, with tests. `just check` must pass; CI runs it on Node 22, 24 and 26.
- **Write commit messages that explain why**, in the imperative ("Price a copy of usage, not the message").
  [Conventional Commits](https://www.conventionalcommits.org/) prefixes (`fix:`, `feat:`, `docs:`) are welcome.
- **Update [CHANGELOG.md](CHANGELOG.md)** under _Unreleased_ for anything a user would notice.
- **Be kind.** This project follows the [Contributor Covenant](CODE_OF_CONDUCT.md).

The full guide, including how to run pi against your checkout and what reviewers look for, is in
[CONTRIBUTING.md](CONTRIBUTING.md).

## Credits and citation

The design, the prompt and the overview figure come from [Freehand](https://github.com/microsoft/FreeHand) by
Zezi Zeng, Yuke Zhao, Muzhao Tian, Yifan Yang, Qi Dai, Bei Liu, Kai Qiu, Bohan Zhuang, Jihua Zhu and Chong Luo
(Microsoft Research), released under the MIT license. See the
[project page](https://microsoft.github.io/FreeHand/) and the [paper](https://arxiv.org/abs/2612.02442). If you use
this idea in research, cite their paper:

```bibtex
@article{zeng2026freehand,
  title   = {Freehand: The Bitter Lesson Comes to Agent Harnesses},
  author  = {Zeng, Zezi and Zhao, Yuke and Tian, Muzhao and Yang, Yifan and Dai, Qi and Liu, Bei and Qiu, Kai
             and Zhuang, Bohan and Zhu, Jihua and Luo, Chong},
  journal = {arXiv preprint arXiv:2612.02442},
  year    = {2026}
}
```

pi-freehand is an independent project. It is **not affiliated with or endorsed by Microsoft** or the pi authors.
Freehand is used here only to name the work this project follows.

## License

[MIT](LICENSE). The adapted prompt in `src/prompt.ts` is derived from Freehand's `prompt.md`, also MIT; its notice is
kept in [LICENSE](LICENSE).
