# pi-freehand (`fh`)

A minimal, scaled-up **FreeHand** agent harness built in TypeScript/Bun on top of [`@earendil-works/pi-ai`](https://www.npmjs.com/package/@earendil-works/pi-ai) and [`@earendil-works/pi-tui`](https://www.npmjs.com/package/@earendil-works/pi-tui).

> **Thesis ([arXiv:2612.02442](https://arxiv.org/html/2612.02442v1)):** *Give a frontier model a shell, its own editable memory, and a meter—and let it decide everything else.*

## Architecture

| Module | Responsibility |
|---|---|
| `src/prompt.ts` | ~200-word descriptive FreeHand prompt, single `bash(command, timeout_s?)` tool, progressive skill & `AGENTS.md` discovery (`--no-skills`, `--no-context-files`, `--append-system-prompt`) |
| `src/context.ts` | Canonical editable `context.json`, `.state/opaque.json` signature sidecar (text-hash checked), `last_good` auto-revert, structural pair validation, `{"type":"image","path":"..."}` loader |
| `src/session.ts` | Append-only tree-structured `journal.jsonl`, `--session-dir` / `--session-id`, `/tree`, `/fork`, `--resume` |
| `src/snapshot.ts` | Shadow git repository per workdir (`~/.pi-freehand/snapshots/`) for `/diff` and `/undo` (`--snapshots` / `--no-snapshots`) |
| `src/bash.ts` | Pluggable `BashBackend` (`local`, `seatbelt`, `worktree`, `docker:<container>`, `ssh:<host>`), post-exit pipe grace, tracked PGID cleanup, bounded-RAM disk spill |
| `src/loop.ts` | FreeHand ReAct loop, pre-call & mid-turn `context.json` adoption, overflow detection, stream idle watchdog, full per-call usage (`assistant_end`), cache-aware meter |
| `src/spawn.ts` | Headless `fh run` / `-p` runner with `--budget-usd`, `--timeout`, `--bash-timeout`, `--cache-retention`, `--mode json --json-no-deltas` |
| `src/export.ts` | Standalone HTML session exporter (`fh export <target> [out.html]`) |
| `src/tui.ts` | Differential `pi-tui` frontend (`/model`, `/effort`, `/diff`, `/undo`, `/context`, `/tree`, `/fork`, `/export`, `/resume`, `!cmd`) |

## Quick Start

```bash
bun install
bun run src/cli.ts models                         # reuses ~/.pi/agent/auth.json automatically, or run `fh login`
bun run src/cli.ts                                # interactive TUI
bun run src/cli.ts run "fix tests"                # headless
bun run src/cli.ts -p --mode json -- "fix tests"  # headless JSONL
bun run src/cli.ts export <session-id>            # export transcript.html
```

Link `fh` globally into `~/.bun/bin`:

```bash
make link
```

## Verification

```bash
bun run typecheck
bun run e2e
```
