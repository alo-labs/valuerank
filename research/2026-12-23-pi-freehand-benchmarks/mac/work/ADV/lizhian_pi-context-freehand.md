# pi-context-freehand

English | [简体中文](README.zh-CN.md)

FreeHand-style model-managed context for [Pi](https://pi.dev/). The task model sees its context size, session usage, and elapsed time after each tool turn, decides when to shorten, drop, or hand off earlier history, and can recall any original entry (including images) by ID.

## Install

Tested on Pi 1.7.0.

```sh
pi install npm:pi-context-freehand
```

Or install directly from GitHub:

```sh
pi install git:github.com/lizhian/pi-context-freehand
```

To try it for one invocation, run `pi -e npm:pi-context-freehand`. If Pi is already running after a permanent install, run `/reload`.

## How it works

```mermaid
flowchart TD
    Start["Model sees [context_freehand] status line"] --> Call{"Tool turn calls context_freehand?"}

    Call -->|"No, other tools"| Status["turn_end: attach status line to last toolResult via context_edit"]
    Call -->|"inspect / recall"| ReadOnly["execute: return entry list or original page + images"]
    ReadOnly --> Status

    Call -->|"shorten / drop"| ValidateEdit["execute: validate target & alternation, return receipt"]
    ValidateEdit -->|"batch completes"| ApplyEdit["turn_end: append context_edit (replace or null) + status line"]

    Call -->|"handoff (sole call)"| Contest{"Earlier extension changed turn?"}
    Contest -->|No| ApplyHandoff["turn_end: append compaction summary + status line (omit turn if partial)"]
    Contest -->|Yes| BackOut["turn_end: skip handoff and append retry notice"]

    Status --> Project["Pi projects next-turn context (raw history stays on disk for recall / /tree)"]
    ApplyEdit --> Project
    ApplyHandoff --> Project
    BackOut --> Project
    Project --> Start

    AutoCompact["Pi threshold auto-compact"] -.->|"cancelled unless --freehand-auto-compact"| CompactGate["session_before_compact (overflow recovery & /compact stay on)"]
    StatusCmd["/freehand status"] -.->|"read-only report"| Project
```

After each completed tool turn, the extension attaches a `[context_freehand]` status line (turn count along the current branch, estimated context usage, session-wide tokens and cost, and elapsed time) to that turn's final `toolResult` via a `context_edit`. That keeps raw tool outputs clean on disk and in the TUI, avoids injecting extra user-role messages on strict providers (Bedrock, Gemini, OpenAI-compatible endpoints), preserves prompt-cache prefixes across turns, and removes the status line automatically if that turn is later shortened or dropped.

Pi's threshold auto-compaction is disabled by default so the model owns routine cleanup, matching FreeHand. Overflow recovery and manual `/compact` still work; overflow recovery needs Pi's `compaction.enabled` setting to stay `true` (the default). Pass `--freehand-auto-compact` to keep Pi's threshold auto-compaction enabled.

The model manages its context through one model-only tool, `context_freehand`:

| Action | What it does |
| --- | --- |
| `inspect` | Shows the current usage line, any read-only active context (`compactionSummary`, `branchSummary`, `bashExecution`), and active editable entries (`toolResult`, `assistant`, `user`, `custom`) in chronological order (30 per page via `offset`, with a largest-entries hint on multi-page contexts). Excludes the current in-flight turn and unsent error/aborted turns. With `archived: true` it lists the entries no longer in context (dropped, or behind a handoff or `/compact`) so the model can find and `recall` them; the default view counts them. |
| `shorten` | Replaces an earlier entry with model-written text (up to 20,000 chars) prefixed with `[context_freehand summary of <id>; use recall for the original]`. The model decides what to write, including a rewrite that is not shorter. Preserves assistant `toolCall` blocks, signed/redacted `thinking` blocks, and `textSignature`s in their original order; an entry holding only those has nothing to replace. |
| `drop` | Omits an earlier entry with what must leave with it: a `user` message takes its whole exchange (up to the next user message or read-only message such as `!` bash output), an assistant tool turn takes the `toolResult` entries that directly follow it, and a plain assistant reply or `custom` message leaves alone. Refused when it touches the current turn or would leave the conversation starting with an assistant turn or with two user turns or two assistant turns side by side, which strict providers reject. |
| `handoff` | Must be the only tool call of its turn, and is not applied (the model is told to call it again) if an earlier extension already proposed a compaction, a message, or new content for that turn. Text another extension's `tool_result` hook adds to the handoff receipt, and edits other extensions make in the same turn to entries the handoff hides, are carried into the summary. Compacts earlier history into a standalone model-written summary (up to 20,000 chars) via a Pi `compaction` entry, followed by a fresh `[context_freehand]` line that supersedes those with a lower turn number. Omit `id` to start fresh (`firstKeptEntryId: null`), or pass `id` (a `user`, `assistant`, or `custom` entry that is not the first message in context) to keep that entry onward verbatim (the handoff turn itself is omitted so the summary is not duplicated). A cut at a `user` or `custom` entry yields summary + user, the same shape Pi's `/compact` produces. Earlier entries remain recallable by ID. |
| `recall` | Reads a bounded 2,000-character page of any `user`, `assistant`, `toolResult`, or `custom` entry on the active branch (including shortened, dropped, and pre-handoff ones; not summaries or `!` bash output), re-attaching original image blocks on the first page (`offset: 0`). |

Edits and handoffs apply at `turn_end` only if the tool batch completes without an abort. Beyond provider rules, nothing gates an edit on size: each edit invalidates the provider's prompt cache after the edited entry and the edit call itself stays in context, so the model is told to edit large entries and batch edits together, and the next status line shows the effect.

Known limit: unlike FreeHand, a provider rejection of an edited context is not rolled back automatically. Pi asks the provider to drop thinking blocks whose prefix changed only for Anthropic models with mid-conversation effort support and for Bedrock Claude Opus 4.7+ and 5-series models outside GovCloud. Other Claude thinking setups (other direct Anthropic models, Bedrock Claude 4.5/4.6, GovCloud) may reject a replay after an earlier entry is edited. Use `/tree` to return to a point before the edit.

Inspired by [Microsoft FreeHand](https://github.com/microsoft/FreeHand), which needs none of this coordination: one process, one editor of the transcript. Built on [Pi's native `context_edit`](https://docs.pi.dev/latest/session-format#contexteditentry) and `compaction` session entries instead of letting the model rewrite raw transcript JSON.

## Example

**Before** — after a large test log (`#3`) and an unrelated file read (`#4`–`#5`), `inspect` shows:

```text
[context_freehand] turn 3 | context 18,900 / 200,000 tokens (9%) | total in 41,200 (cached 19,800) out 1,450, $0.0520 | 2.1 min elapsed
Active entries (1–7 of 7, oldest first):
#1  a1b2c3d4  user  47 chars  Fix the flaky auth test and run the full suite.
#2  b2c3d4e5  assistant  39 chars  [tool call bash {"command":"npm test"}]
#3  c3d4e5f6  tool bash  42,800 chars  FAIL test/auth.test.ts:42 ... (800 lines of test output)
#4  d4e5f6a7  assistant  46 chars  [tool call read {"path":"src/legacy.ts"}]
#5  e5f6a7b8  tool read  18,500 chars  // unrelated legacy module checked by mistake ...
#6  f6a7b8c9  assistant  120 chars  Found the race in src/auth.ts. [tool call edit ...]
#7  07a8b9c0  tool edit  20 chars  Updated src/auth.ts.
```

**Model batches two edits in one turn** (preserving cache and pairing):

```json
{ "action": "shorten", "id": "c3d4e5f6", "summary": "npm test failed only in test/auth.test.ts:42 (token expiry race). Other 84 tests passed." }
{ "action": "drop", "id": "e5f6a7b8" }
```

**After** — at `turn_end`, `#3` is replaced with the summary and `#4` + `#5` are dropped together as a tool pair (3 `context_edit` entries applied; raw history stays on disk for `recall`):

```text
# Status line attached to the edit turn's last toolResult:
[context_freehand] turn 4 | context ~3,600 / 200,000 tokens (2%) | 3 edits applied | total in 60,400 (cached 38,500) out 1,620, $0.0640 | 2.4 min elapsed

# Earlier entries in active context (plus the edit turn itself until dropped or handed off):
Archived: 2 (inspect archived=true, then recall by id)
#1  a1b2c3d4  user  47 chars  Fix the flaky auth test and run the full suite.
#2  b2c3d4e5  assistant  39 chars  [tool call bash {"command":"npm test"}]
#3  c3d4e5f6  tool bash  156 chars  [context_freehand summary of c3d4e5f6; use recall for the original] npm test failed only in test/aut
#4  f6a7b8c9  assistant  120 chars  Found the race in src/auth.ts. [tool call edit ...]
#5  07a8b9c0  tool edit  20 chars  Updated src/auth.ts.
```

When the bug-fix phase finishes, the model can call `handoff` alone with a standalone summary (noting recall IDs like `c3d4e5f6`), collapsing the earlier turns into a single `compaction` entry while keeping originals recallable by ID.

## Status command

Run `/freehand` or `/freehand status` to inspect the current session without adding anything to model context: active vs. raw branch character size (including `/compact` effects), active/archived entry counts, top 3 largest active entries, auto-compact mode, session-wide cache hit rate and spend, and branch-scoped FreeHand call/applied counts. In print mode (`-p`), the report is printed to `stderr` (under Pi's stdout guard).

## Do not combine with other context-modifying extensions

This extension assumes it is the only one rewriting context. It reads what it proposed during a turn, not the projection every other `turn_end` handler will leave behind, so two extensions editing the same entries in the same turn can overwrite each other: a `shorten` summary may be written from pre-edit text and paste over an unread correction, or carried text may include an edit that was withdrawn later in that turn. A `handoff` still backs out when another handler already proposed a compaction, a message, or new content, but if that handler also hides the handoff receipt the "call it again" notice has nowhere to go. `/freehand status` also assumes no other extension writes `replacement: null` `context_edit` entries when counting dropped entries.

Prefer running it alone. Extensions that only read the session, add unrelated tools, or edit entries in other turns are fine. If another extension rewrites the same context, expect the model to occasionally act on stale content, and check `inspect` or `recall` when that matters.

## Test

Run `npm test` with Pi 1.7.0 on your PATH. The CLI tests use Pi's scripted Faux provider and isolated session directories, with no credentials or model service required.

## Community

- [LINUX DO](https://linux.do)

## License

[MITNC-1.0](LICENSE)
