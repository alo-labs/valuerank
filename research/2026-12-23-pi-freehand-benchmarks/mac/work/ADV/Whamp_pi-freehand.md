<img src="assets/icon.svg" width="64" height="64" alt="">

# pi-freehand

Give Pi a shell, an editable conversation, and a meter. Pi continues to run the
session, execute tools, and talk to the model. The FreeHand behaviors are opt-in.

## Install and try

Requires Pi 1.8.0 or a compatible version.

```sh
pi install git:github.com/Whamp/pi-freehand
pi --freehand
```

Use `pi install ./pi-freehand` from a parent directory for a local checkout, or
`pi -e ./pi-freehand --freehand` to try it for one invocation.

## Settings

- `--freehand` starts with FreeHand enabled. `/freehand on` and `/freehand off`
  switch modes in a running session.
- `/freehand status` shows the mode, feature choices, and context file path.
  `/freehand` does the same.
- `/freehand <feature> <on|off>` sets one feature. Choices persist in the active
  session branch and apply when FreeHand is on. Imported and forked sessions
  need their own local opt-in.

| Feature | Default in FreeHand mode |
| --- | --- |
| `prompt` | Use Microsoft's FreeHand prompt with Pi's context-file instructions. |
| `bash` | Declare only the tool named `bash`. A registered override takes precedence. Pi's built-in version accepts a model-set `timeout` in seconds. For long jobs use `nohup` with redirected input and output. |
| `meter` | Append one model-visible meter line per turn and show it in the footer. Use raw Pi usage for the totals so deleting a meter line has no effect on accounting. |
| `context` | Mirror the conversation to an editable JSON file. |
| `compaction` | Cancel automatic compaction. Pi's manual `/compact` can run after a provider request accepts any pending context edit. |

The meter reports the last model request's input tokens as context size. Input
includes cache reads and writes, with cache reads shown separately. Totals include recorded usage for the active branch, including manual
compaction. Cost comes from Pi's provider or catalog accounting. Elapsed time
starts when Pi created the session.

## Context file

Pi's agent directory holds `freehand/session-<id>-<file-key>/context.json`. The
key comes from the session file path so copies with the same ID get separate
mirrors. The path respects `--agent-dir`. For `--no-session`, FreeHand uses a
process-specific directory and removes it on normal shutdown.

After each turn, the file reflects Pi's current conversation projection. Each
item in `messages` has the Pi entry's `id`, `role`, and `content` array.
Keep the top-level `leafId` field with the file. Pi owns the system prompt and tool declarations. A user entry looks like this.

```json
{
  "id": "c3d4e5f6",
  "role": "user",
  "content": [{"type": "text", "text": "Keep this detail."}]
}
```

- Remove an item to omit it from future requests, or change its content.
  Keep each entry's ID and role. Pi retains the original session history.
- Keep tool calls paired with their results. The editor can replay unchanged
  reasoning and tool-call blocks from their original entry. To shorten an
  assistant reply, edit its text. Pi uses provider signatures from unchanged
  original blocks.
- To add an item, append a message with `"role": "user"` and omit the ID. Pi
  records it as a custom message and sends it in the user role. Reload the
  editor buffer after adoption to pick up the new ID before saving again.
- Pi keeps existing entries in their original order. FreeHand skips changes
  to roles, entries whose IDs are unknown, additions in the middle, and edits
  to read-only entries such as compaction and branch summaries. It adds one
  note when it skips any unsupported change or a stale edit to content that has since changed.
- A content array in a user message or tool result can include an image part,
  for example `{"type":"image","data":"<base64 bytes>","mimeType":"image/png"}`.
  Use PNG, JPEG, GIF, or WebP with standard base64. The model must support
  images, and Pi's image-blocking setting still applies.

An edit made with Bash is adopted at the end of that turn and reaches the next
provider request. Save external edits while Pi is idle. Pi 1.8.0 gives extensions
a read-only session manager outside the turn boundary, so the first request
of the next run uses the existing history. FreeHand applies the idle edit at
that turn's boundary, even if the old conversation caused the request to fail.
The following request sees the repair. Malformed files
produce a harness note and Pi continues with the previous conversation.

The native format starts from Pi's saved history when you upgrade a session
that used the older FreeHand context file. Save any text you want to carry
over from the older file and add it to the new projection.

The edit stays pending until a provider request using the new context succeeds.
If the provider returns HTTP 400, 413, 415, or 422, or streams a request
validation error, FreeHand
restores the previous content, omits the failed reply, and retries once. Rate
limits, server failures, and network errors leave the edit pending. When a
pending edit blocks `/compact`, send a prompt so the provider can accept the
edit before Pi summarizes it. Interactive forks and tree summaries also wait
for acceptance. You can navigate the tree without a summary while an edit
is pending. If you have saved a change that FreeHand has yet to adopt, send a
prompt to adopt it or undo the file save before changing branches or compacting.
Formatting-only saves count as file changes.

## How this fits into Pi

- `before_agent_start` supplies the prompt. It attaches Pi's already loaded
  environment, context files such as `AGENTS.md`, and skill names, descriptions,
  and paths as a conversation message alongside the first request. This lets
  the model edit project context while keeping the system prompt short.
  Deleting the project message removes it from later requests. When Pi reloads
  changed project files or you switch projects, FreeHand sends the current
  project context. If manual compaction drops the project message, FreeHand
  resends the loaded project context unless you deleted the message. Edits to
  its text are lost when compaction drops it.
- `session_start` restores the session settings and the tool loadout.
  Switching the mode off restores the prior tools, new tools Pi activated during
  bash-only mode, and Pi's own prompt for the next request.
  If Pi excludes Bash, the status reports `bash=unavailable`.
- `turn_end` adds the meter as a hidden Pi custom message. Pi passes it to the
  model, and the extension displays the same line in the footer. Pi sends the
  meter and edit notes as user-role text. Upstream FreeHand sends its harness
  messages in the developer role on OpenAI Responses. The edit adoption note
  precedes the meter for the turn that made the edit.
- `turn_end` also adopts file edits as branch-local Pi `context_edit` and
  `custom_message` entries. Navigating to a leaf before an edit reveals the
  original content. Accepted edits and pending rollback survive reload and
  resume. `agent_before_settle` requests the retry after restoring the
  previous content.
- `session_before_compact` cancels threshold and overflow compaction while
  the feature is on. It also cancels compaction while an adopted edit awaits
  provider acceptance. After acceptance, Pi's usual manual compaction
  summarizes the edited projection.

A feature switch stops the extension adding new messages for that feature.
Native edits still apply on their branch. Pi owns model transport, retry
policy, and provider-specific context conversion. Use one live Pi process per
session. Extensions that change the prompt, tool loadout, or request context
can change what reaches the model.

## Limits

- Wait for the provider to accept edits before running `pi --fork`. Pi can
  copy an unaccepted edit before the extension loads, and the copy lacks
  the source session's local rollback approval.
- Adopt saved edits before forking or closing an in-memory session. A save
  that exists only in its mirror can be lost. In-memory forks can inherit
  the Bash-only loadout in normal mode because Pi supplies no parent session
  file. A persisted fork records the restored loadout on its first request.
  Reopening it before that request can restore the inherited declaration.
- Pi's SDK does not expose resolved tool modifiers. Resuming a Bash-only
  session with a non-Bash modifier such as `-read` can restore that tool when
  FreeHand is switched off. CLI tool restrictions are available to FreeHand.
- SDK callers that set `agentDir` must also set the same
  `PI_CODING_AGENT_DIR` for FreeHand's files. Use separate processes for
  distinct agent directories.
- Adopted edits are stored in Pi's session file and follow its permissions.
  Use a private Pi session directory for sensitive context.
- Keep FreeHand enabled until edits to its own notes are accepted. Switching
  it off hides those notes, so a successful request can accept a batch that
  contains an unseen note. Finish accepting project message edits before
  reloading changed resources. Rollback assumes one writer for an edit target
  and can overwrite a newer change to the same item.
- Repeating identical assistant text around provider-owned reasoning or tool
  calls can make an edit ambiguous. Edit the original text in place if
  FreeHand skips the replacement.
- The meter can report zero context tokens when a provider omits usage.
  When Pi routes a virtual model, the meter can display the virtual model's
  window.

## Development

Run `pnpm install --frozen-lockfile` and `pnpm check` for types, lint, formatting,
and tests. Run `pnpm test:mutation` for Stryker's mutation gate. The local
security review workspace is in `.deepsec`.

## License and attribution

`pi-freehand` is licensed under the MIT License; see [LICENSE](LICENSE).

The prompt is adapted from Microsoft FreeHand at commit
`09fdd4dbbc1de89080eafb8c08c5718222aff1c4`. Its MIT license and copyright
notice are in [LICENSE-FreeHand](LICENSE-FreeHand). [Upstream prompt](https://github.com/microsoft/FreeHand/blob/09fdd4dbbc1de89080eafb8c08c5718222aff1c4/src/freehand/prompt.md) ·
[Freehand paper](https://arxiv.org/abs/2612.02442)
