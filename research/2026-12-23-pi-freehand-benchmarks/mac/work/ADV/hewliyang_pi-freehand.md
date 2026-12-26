# pi-freehand

[Freehand](https://github.com/microsoft/FreeHand) for [Pi](https://github.com/earendil-works/pi). Replaces Pi's system prompt with Freehand's prompt, adds a per-turn usage meter, and exposes the session transcript for the model to edit directly.

![Session trace showing the model trimming a tool result in transcript.json](docs/freehand-trace.svg)

## Install

```bash
pi install git:github.com/hewliyang/pi-freehand
```

From a local clone: `pi -e ./pi-freehand`. Uninstall: `pi remove git:github.com/hewliyang/pi-freehand`.

## What it does

- **System prompt**: swaps Pi's default prompt sections for Freehand's ~200-word prompt while keeping `AGENTS.md`, skills, cwd, and Pi's tools unchanged.
- **Editable transcript**: writes the current context to `~/.pi/agent/freehand/<session-id>/transcript.json` before each request. Any edits are applied on the next request.
- **Usage meter**: appends a hidden `freehand` message after tool-using turns (and updates the footer) with context size, totals, cost, elapsed time, and prompt cache hit/write stats.
- **Compaction**: disables Pi's automatic threshold compaction (honors `compaction.reserveTokens` if set; `/compact` and overflow recovery still work).
- **Prompt caching**: on `anthropic-messages` models, places up to 2 extra cache breakpoints at earlier turn boundaries so edits far back don't invalidate the whole prefix.
- **Chat view trimming**: drops older rendered TUI lines past ~6,000 down to ~4,000 (`PI_FREEHAND_CHAT_LINES`) since compaction is off.

## Commands

Enabled by default and saved per session:

- `/freehand` toggles on/off
- `/freehand on|off|status` sets or prints state

Turning it off restores Pi's prompt and compaction; previous transcript edits remain.

## `transcript.json`

`transcript.json` has the shape `{"items": [...]}`, with one entry per model-visible message and its session entry `id` (`null` for non-editable entries like compaction summaries).

Edits are saved as Pi `context_edit` entries, so they survive resumes and stay on their branch:

- **Supported**: deleting items, modifying an item's `content` (including adding image blocks to `user` or `toolResult` items).
- **Ignored**: adding new items, reordering, or editing other fields.

Deleting a tool call also removes its result; deleting a result replaces it with Pi's `"No result provided"`.
