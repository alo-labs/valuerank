# FREEHAND for Pi

Two proofs of concept, one per folder:

- **v1, `index.ts`**: the paper as written. The model's context is an editable `transcript.json` it changes with bash.
- **v2, `sqlite/`**: the server shape. Context is working memory in SQL tables, edited through a `memory` tool; bash is meant to run remotely. See [v2](#v2-working-memory-in-sqlite) below.

A proof of concept of *FREEHAND: The Bitter Lesson Comes to Agent Harnesses* (arXiv 2612.02442), built as a single [Pi](https://github.com/earendil-works/pi) extension.

The paper's rule: **give the model a shell, its own memory and a meter, and let it decide the rest.**

## Run it

```bash
npm install -g --ignore-scripts @earendil-works/pi-coding-agent   # Pi 1.10+
cd your-project
pi -ne --no-builtin-tools -e /path/to/freehand/index.ts
```

`-ne` stops other extensions from adding prompt text or tools. `--no-builtin-tools` leaves FREEHAND's `bash` as the only tool (the extension also enforces this). Use `/transcript` to print the path of the model's context file.

## How the paper maps onto Pi

| FREEHAND piece | Paper | Here | Pi hook |
|---|---|---|---|
| Prompt | ~200 words describing the runtime, no workflow or reminders | `buildPrompt()`, ~230 words. AGENTS.md, skills and tool guidelines are dropped | `before_agent_start` → `systemPrompt` |
| Shell | One bash tool, model sets each timeout (default 120 s, max 86 400 s) | Pi's own bash (streaming, process-tree kill, renderer), wrapped with that timeout policy | `registerTool("bash")` + `setActiveTools(["bash"])` |
| Memory | History is an editable `transcript.json`; the model can prune, condense, insert images | `.freehand/<session>/transcript.json`. Before every request the harness reads it, appends new messages, saves it, and sends exactly that | `context` |
| Meter | One line per turn: context size, tokens, cost, elapsed, no advice | `[freehand] context ~X/Y (Z%) · tokens in … · cost $… · elapsed …`, appended to the newest message | `context` |
| No presets | No auto-compaction | Threshold compaction is cancelled. `/compact` still works for the user | `session_before_compact` |

## How the memory loop works

1. Pi keeps its normal, append-only session log. That is the audit trail, and the model never edits it.
2. On each request, the extension finds the last Pi message it has already copied (`lastSeenKey`), appends everything after it to `transcript.json`, adds the meter to the newest message, and saves.
3. The model edits the file with ordinary shell tools (`jq`, `python`, `node`, `sed`). Its next request sees exactly the edited file plus whatever happened since.
4. If Pi rewrites history underneath (overflow compaction, `/tree`, fork), the key is no longer found, so the transcript is rebuilt from Pi's view and the model is told.

Safety rails that keep a model-edited file sendable:

- **Validation + last-valid copy.** If the JSON is broken or isn't a message array, it moves to `transcript.invalid.json`, the last valid copy is restored, and the meter says so.
- **Repair on send** (the file itself is not rewritten). System messages and orphan tool results are dropped. Tool calls whose results were deleted get a stub result. A leading non-user message gets a one-line user stub. Providers reject transcripts that break these rules.
- **Images are files.** Inline base64 images are written to `images/<hash>.png` and referenced as `{"type":"image","path":…}`. The model can add its own the same way (screenshots, plots), and the harness inlines them at send time.

## Where this differs from the paper

- **Message format.** The paper stores the provider's native format. This build stores Pi's unified format (`user` / `assistant` with `toolCall` blocks / `toolResult`), because Pi is multi-provider and some transports send only deltas at the payload level. The model gets the same freedom, and one file format works across providers.
- **Output truncation is kept.** Pi's 50 KB / 2 000-line tail cap stays, with the full output saved to a file. The paper doesn't say how it bounds output. Without a cap, one `cat` can overflow the context before the model gets a chance to manage it.
- **Overflow compaction is a safety net.** It only fires on a real provider overflow, and the transcript is rebuilt afterward.
- **Context size is an estimate** (chars/4, plus ~1 600 tokens per image), taken from what is actually sent. The tokens and cost figures are exact provider usage.
- **The prompt is my wording.** The paper's analysis is from the PDF text, and I didn't reproduce its prompt verbatim.
- **No sandbox.** The paper pairs this with OS-level sandboxing and permissions. Run it in a container or devbox.

## Tests

`test/freehand.test.ts` drives a real Pi `AgentSession` with a scripted model (11 tests). It covers the prompt and the single tool, the meter, self-pruning and what the next turn sees, the full log staying intact, broken-file recovery, Pi-only tool details kept out of the file, image externalization, a second prompt building on the edited transcript, timeouts (default, model-set, >24 h rejected), and compaction cancellation.

To run them inside a Pi checkout:

```bash
cp index.ts  <pi>/packages/coding-agent/examples/extensions/freehand/index.ts
cp test/freehand.test.ts         <pi>/packages/coding-agent/test/
cp test/freehand.vitest.config.ts <pi>/packages/coding-agent/
cd <pi>/packages/coding-agent && npx vitest run -c freehand.vitest.config.ts
```

`smoke/scripted-model.ts` runs the same flow through the published `pi` CLI without an API key (see the comment at the top of the file, and pass `</dev/null` in print mode).

## Notes for building this into your own harness

- **The trick is one function.** `projection = repair(file + new messages since lastSeenKey)`, recomputed before every request. Everything else is plumbing.
- **Keep two histories.** One is the model's editable working memory. The other is an immutable log for audit, replay and evals. In a bank, the second one is non-negotiable, and FREEHAND doesn't need to touch it.
- **Prompt cache.** Edits invalidate the cache from the edit point onward. The meter is persisted into the file rather than injected fresh, so unedited prefixes stay cacheable. The paper's ablation (self-managed context: 5–18% cheaper) suggests the model's pruning pays for the misses.
- **Gate by model tier.** The paper's lower-tier results go the other way (first-party harnesses win by 5–7 points). Keep FREEHAND as a mode for frontier models, not the default for every model.
- **Evaluate before deciding.** Run the same task set through your current harness and through this one, and compare pass rate, cost per task and wall time. The meter and Pi's session log give you all three.

## v2: working memory in SQLite

The file is swapped for two tables. This matches a server that keeps the model's memory in its own database while bash runs in a remote sandbox (here bash stays local, as Pi's built-in).

```bash
pi -ne --no-builtin-tools -e /path/to/pi-freehand/sqlite/index.ts   # FREEHAND_DB=/path/memory.db to choose the database
```

**Schema** (`sqlite/index.ts`, `MemoryStore`):

- `memory`: one row per session. `version` (bumped only by the model's edits), `tokens`, `last_seen_key` (the last Pi message copied in).
- `memory_item`: one row per item, ordered by `pos` (a real number, so notes can go between items). `kind` is `user`, `step` or `note`. `body` is the item's Pi messages as JSON. `entry_keys` links back to Pi's log.

**Behavior:**

- **Remember by default.** Before each request the harness inserts the new messages as items. Most turns only insert rows, so the rendered prefix is unchanged and stays prompt-cacheable.
- **A step is one row:** an assistant message together with its tool results. A call can't be separated from its result, so there's no repair pass. Rendering only stubs a call whose result never arrived, and folds a note into the neighbouring user turn so no provider sees two user turns in a row.
- **One `memory` tool.** `list` gives id, kind, token size and a one-line preview per item, plus the version. `view` shows one item in full. `drop`, `replace` (the item becomes a note in the same place) and `note` (insert after an item; `after: 0` puts it first).
- **Edits report the new totals,** e.g. `dropped #2 · memory version 1 · 3 items · ~267 tokens (was ~2659)`, so the model can check an edit without another `list` (in the live test, that extra `list` was a whole turn).
- **Compare-and-swap.** `drop`, `replace` and `note` must pass the version from the latest `list`, and a stale one is refused ("List it again"). Appends don't bump the version, so a turn passing doesn't invalidate what the model read; only another edit does. Two parallel edits with the same version: one wins, one is refused (tested).
- **Meter** adds the item count and version: `[freehand] context ~X/Y · memory N items vK · tokens in … · cost … · elapsed …`.
- **Pi's session log is the audit trail.** It's never edited or sent. Every memory edit is a tool call in it, so the memory can be rebuilt as of any point.
- If Pi rewrites its own history (overflow compaction, `/tree`, fork), memory is rebuilt from it, the version is bumped, and the model is told.

**Moving to production (Postgres + remote sandbox):** `pos` becomes `numeric`, `body` becomes `jsonb`, and the CAS is `UPDATE memory SET version = version + 1 WHERE session_id = $1 AND version = $2` in the same transaction as the item change, with zero rows updated meaning stale. `bash` wraps the sandbox's remote exec. For long timeouts, start the command detached under a job ID and reattach after a server restart instead of re-running it.

**Tests:** `test/freehand-sqlite.test.ts` (7 tests) covers both tools being exposed, remember-by-default, list/drop and what the next request sees, the stale-version refusal (and that appends don't cause it), parallel edits, note placement and folding, call/result pairing, orphan results, and unanswered calls. In a Pi checkout, copy `sqlite/index.ts` to `packages/coding-agent/examples/extensions/freehand/sqlite/index.ts` next to v1 and run the same vitest config. `smoke/scripted-model-sqlite.ts` runs v2 through the published CLI.

## Future work: context budget and output cap

See also [docs/remote-bash.md](docs/remote-bash.md) for running bash in a remote sandbox.

Not implemented. Two separate concerns, which this proof of concept still mixes together:

- **Context budget (harness-owned, mechanical):** how much context a session may use, and how big a single tool result may be. Deterministic rules, with no model judgment.
- **Context management (model-owned, judgment):** what the model keeps, condenses or drops. In v2 this is the `memory` tool. It should be renamed `context` (tables `context` / `context_item`), because "memory" suggests something that persists across sessions, and that name is better kept free for a real cross-session store.

### Why a budget is still needed

The paper's harness puts no cap on tool output: full output arrives, and the model trims it from its transcript. This build kept Pi's fixed 50 KB / 2,000-line cap instead, which removes most of the pressure that makes pruning worthwhile. That's one reason the model never pruned in our runs: peak usage was ~50k tokens of a 500k window, Pi never auto-compacted, and the model never edited its context.

Removing the cap entirely doesn't work either: a result that doesn't fit makes the next request fail. The cap should follow the space actually left, not a fixed size.

### Proposed rule: cap results to the remaining headroom, and spill the rest

```
max_result = window - used - reserve
reserve    = model max output tokens + a small margin to act
```

- **Dynamic, not fixed.** Early in a session the cap is effectively off: with 450k free, a 164 KB file arrives intact, as in the paper. It only kicks in as the context fills up, so it's a safety limit rather than a preset.
- **Why the reserve:** a result that exactly fills the headroom still leaves the model stuck. It can't reply, or even call `context` to prune. The reserve keeps room for that next step.
- **Spill, don't drop.** When a result exceeds `max_result`, store the full output (a file in the sandbox or a row in the server database) and return head + tail + a pointer, sized to fit. The model can `grep` or `sed` the stored copy later.
- **Count tokens conservatively** (e.g. chars / 3, not / 4). Providers reject on tokens, and numeric data such as CSV tokenizes poorly: the 51 KB catalog dump in our runs was ~22k tokens.
- **Report it in the meter** when it fires, e.g. `[freehand] result spilled: ~182k tokens > ~41k free, full output at <path>`, so the model knows it saw part of the result.
- **Budget ≤ model window.** `window` can be set below the model's real limit, to make pruning start earlier or to bound cost.

This keeps the split clean. The budget protects the session even when the model never prunes, which is what happened in every run so far. The `context` tool lets the model do better than the mechanical rule when it chooses to.
