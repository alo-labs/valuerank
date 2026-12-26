# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and versions follow [Semantic Versioning](https://semver.org/).
pi shows entries newer than the installed version after an update, so write them for users.

## [Unreleased]

## [0.2.0] - 2026-12-05

### Changed

- **Freehand mode now keeps your MCP servers.** It used to leave `bash` and nothing else. It now keeps `bash`, MCP
  tools, and `codemode` and `tool_search` (how pi reaches MCP servers that are not declared directly). Without MCP
  servers nothing changes. For the old behavior, set `PI_FREEHAND_TOOLS=bash` or run with `--no-mcp`.
- The mode narrows pi's tool selection instead of replacing it, so `--tools`, `--exclude-tools`, `defaultTools` and
  MCP `exposure` keep working. A tool outside the selection is refused if it is called.
- The prompt replaces only pi's preamble instead of the whole prompt. pi adds `AGENTS.md`, skills and the working
  directory in its own format, and `APPEND_SYSTEM.md`, `--append-system-prompt` and other extensions' prompt
  sections (such as the MCP server list) are no longer dropped.

### Added

- `PI_FREEHAND_TOOLS`: the tools Freehand mode keeps, as names or `*` patterns. `+read,+edit` adds to the default,
  `bash` or any other plain list replaces it, and `*` leaves pi's selection alone. Child runs inherit it.

## [0.1.0] - 2026-12-05

### Added

- Published on npm as `@seandavi/pi-freehand` (the unscoped `pi-freehand` is an unrelated package).
- Freehand mode for pi (`--freehand` or `PI_FREEHAND=1`): one `bash` tool and Freehand's runtime prompt, adapted.
- A meter line after every turn: turn, context, tokens and cache share, cost, budget, elapsed time, depth.
- Usage roll-up from nested `pi -p` runs through `[freehand:usage]` markers on stdout and stderr, counted once per
  child and recorded in pi's own usage totals.
- Dollar and token budgets passed down to children, reported or enforced (`PI_FREEHAND_BUDGET_HARD=1`).
- `PI_FREEHAND_MAX_DEPTH` to refuse tools below a depth.
- `PI_FREEHAND_PRICE_AS` to estimate cost for zero-rate models.
- Documentation: frontier models only; why history stays append-only (prompt cache); how usage rolls up.

### Fixed

- Pricing a zero-rate model with `PI_FREEHAND_PRICE_AS` no longer writes the estimate into the message's own usage
  (pi-ai's `calculateCost` mutates its argument), so pi's footer and saved session keep the provider's figures.

[Unreleased]: https://github.com/seandavi/pi-freehand/compare/v0.2.0...HEAD
[0.2.0]: https://github.com/seandavi/pi-freehand/compare/v0.1.0...v0.2.0
[0.1.0]: https://github.com/seandavi/pi-freehand/releases/tag/v0.1.0
# Notes for coding agents

- Run `just check` (or `npm run check`) before you finish; it is what CI runs.
- Pure logic lives in `src/*.ts` other than `index.ts` and is unit-tested in `test/units.test.ts`. `src/index.ts`
  only wires pi events to it; test it through `test/fake-pi.ts`.
- Keep the model-facing side minimal: no new prompt text, tools or reminders without an issue that justifies them.
- The `[freehand:usage]` marker crosses process and version boundaries: add fields, do not rename them.
- `calculateCost` from pi-ai mutates the usage it is given; always pass a copy.
- `scripts/smoke.sh` spends real money (fractions of a cent). Run it only when asked or when changing marker I/O.
