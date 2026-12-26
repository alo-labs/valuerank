# pi-hand

[Project website and terminal demo](https://pi-hand.dev/)

[![npm](https://img.shields.io/npm/v/%40kriswill%2Fpi-hand)](https://www.npmjs.com/package/@kriswill/pi-hand)
[![Pi Package Catalog](https://img.shields.io/badge/Pi-Package%20Catalog-8062be)](https://pi.dev/packages/@kriswill/pi-hand)
[![CI](https://github.com/kriswill/pi-hand/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/kriswill/pi-hand/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](https://github.com/kriswill/pi-hand/blob/main/LICENSE.md)

pi-hand is a FreeHand-inspired coding terminal and extension for [Pi](https://pi.dev/). **Keep long build logs out of the model’s next request without losing them from your session history.**

Each Bash check has a purpose and its own outcome. In the standalone client, `$` marks a pending command, `✓` a successful result, `⊘` a failure or rejection, and `■` an interruption. The spinner shows elapsed time and reported turn tokens (↑ fresh input, cached reads, cache writes when present, ↓ output), not shell token costs. Click a purpose to see the command and its output, or use **Ctrl+O** to expand all. The model can browse eligible earlier checks with `pictx` alone. Separate calls keep independent results distinct; a pipeline or script has one combined result. [Evidence and permissions](docs/M3.md#default-evidence-view-and-bash-results)

![The standalone pi-hand terminal reproduces a footer failure, repairs it, trims 300 measurements from working context, compacts the session and passes all three layout checks.](https://raw.githubusercontent.com/kriswill/pi-hand/main/media/demo.gif)

## Standalone terminal

**Copy without the rail.** Click `md ⧉` for a completed assistant message’s Markdown, `code ⧉` for a top-level code block (including folded lines), or `table ⧉` for its Markdown table. Expand a command to copy the input and output separately. Use `/copy` to filter and choose by keyboard, including at narrow widths. Hover highlights the controls where supported; ordinary selection is unchanged.

Text uses Pi’s clipboard support. `image ⧉` copies the original displayed attachment (up to 10 MiB) on Wayland with `wl-copy` or X11 with `xclip`. Copy never opens a path or retrieves missing output. A check mark means the clipboard helper accepted the copy; remote terminal clipboard delivery cannot be confirmed.

> pi-hand does not require installation scripts. Our installation, update and release tests run with dependency lifecycle scripts disabled.

Choose **one** installer and keep `--ignore-scripts`. Use Bash ([Git Bash on Windows](docs/WINDOWS.md)) and Node.js 24 for the shared launcher.

**npm**

```sh
npm install -g --ignore-scripts @kriswill/pi-hand
```

**Bun**

```sh
bun add -g --ignore-scripts @kriswill/pi-hand
```

**Windows PowerShell**

```powershell
npm.cmd install -g --ignore-scripts @kriswill/pi-hand
```

Verify the installation with `pi-hand --self-test` (`pi-hand.cmd --self-test` in PowerShell). See [how we check dependency scripts](docs/PUBLISHING.md#dependency-lifecycle-policy).

Run `pi-hand --demo` (`pi-hand.cmd --demo` in PowerShell) for an offline demo with real Bash commands and scripted replies in a temporary project. No account needed.

Type `!` to see the shell prompt and its privacy hint before you run anything. Use `!git status` to run Bash now and share the result with your next message, or `!!git status` to keep it out of model context. Pick a shell for one command with `!zsh: pwd` or `!!pwsh: Get-Location`. [Both forms can be saved in the local session.](docs/CLIENT.md#running-bash-yourself)

Run `pi-hand` in a trusted project. Bash can change files. See [running directly with Bun](docs/CLIENT.md#bun-global-installs) and [updating pi-hand](docs/CLIENT.md#updates). [Installed both?](docs/CLIENT.md#switching-between-npm-and-bun)

`main` ships JavaScript for Node and Bun. Compiled frontends are an [opt-in experiment on `native-bun`](docs/CLIENT.md#javascript-and-experimental-releases).

**First time?** In a fresh standalone session, type `/login` to [connect a provider](docs/CLIENT.md#connect-a-provider), then `/model` to choose a model. No separate Pi installation is required.

In trusted projects, `pi-hand` and `pi --hand` send [context, usage, cost and timing counters](docs/M2.md#m2c--per-call-telemetry) to compatible models with each request. Use `/hand telemetry off` for a temporary comparison or add `--no-hand-telemetry` at launch to disable counters from the first request.

Developing pi-hand itself? In a trusted source checkout, run `bun install --frozen-lockfile --ignore-scripts` and `bun start`. See [live reload and parallel worktrees](docs/DEVELOPMENT.md#live-checkout).

## Already using Pi?

To keep Pi’s own interface, install the extension instead. If you installed it from the Pi catalog, skip the first command.

```sh
pi install npm:@kriswill/pi-hand
pi --hand
```

With the default prompt, trusted native interactive and standalone pi-hand sessions let the model exclude, summarize and restore eligible earlier Bash exchanges without prompting. History stays intact. Use `/hand context undo` to reverse an edit, or launch with `--hand-confirm-edits` to preview and approve edits. Selective recall needs separate consent. Use `--hand-read-only` to disable both model edits and recall. Raw RPC and custom prompts are read-only by default. [Context policy and recovery](docs/M3.md#discovery) · [pressure and accounting](docs/M2.md#context-signals).

Without `--hand`, Pi keeps its normal tools and prompt. In either interface, use `/hand context` to review, exclude or restore older Bash results.

[Terminal guide](docs/CLIENT.md) · [Pi extension](docs/EXTENSION.md) · [Context controls](docs/M3.md) · [Development](docs/DEVELOPMENT.md)

---

Inspired by [Microsoft FreeHand](https://github.com/microsoft/FreeHand) (MIT). Built on [Pi](https://github.com/earendil-works/pi) with AI assistance. Independent of both projects, with no endorsement implied. [MIT license](LICENSE.md) · [Third-party notices](THIRD_PARTY_NOTICES.md)
