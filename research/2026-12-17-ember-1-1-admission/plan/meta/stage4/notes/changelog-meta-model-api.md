---
title: Changelog - Meta Model API
id: changelog-meta-model-api
tags:
- muse-ember-allowance-8ed42b
created: '2026-12-17T06:15:02.726919Z'
source: https://dev.meta.ai/docs/muse-code/changelog
source_domain: dev.meta.ai
fetched_at: '2026-12-17T06:15:02.511414Z'
fetch_provider: crawl4ai
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

[Skip to content](https://dev.meta.ai/docs/muse-code/changelog#kadabra-shell-main)
# [Changelog](https://dev.meta.ai/docs/muse-code/changelog#changelog)
What's new, improved, and fixed in each Muse Code release. For install and upgrade steps, see the [Muse Code overview](https://dev.meta.ai/docs/muse-code).
_December 16, 2026_
  * Create and edit images with Muse Image 2, right in Muse Code; generated images are saved to your project. See [Generate and edit images](https://dev.meta.ai/docs/muse-code/interactive#generate-images)
  * Create videos with Muse Video 2: describe a scene, add reference images or a voice clip, and the clip is saved to `generated_videos/`; for longer films Muse Code plans the shots and joins them. See [Create videos](https://dev.meta.ai/docs/muse-code/video-generation)
  * Generated images now show inline in your terminal as they arrive, in Ghostty, Kitty, iTerm2 and WezTerm
  * New `gamedev` skill for everyone: build, port and debug games and 3D graphics, with a process that plays the build before it ships


  * Background commands that go quiet or stop at a prompt such as `(y/n)` now wake the agent within 5 minutes instead of 30
  * Muse Code checks which of your skills apply before it starts a task, so the right ones load up front
  * When fixing a bug, Muse Code also fixes other places that fail from the same root cause
  * The agent knows whether your workspace uses Git, Sapling or no version control, and runs only the matching tool
  * Forks and side chats keep the source session's approval mode and permissions
  * Slow session starts now show that work is still in progress, with the elapsed time
  * Clearer guidance when a model isn't available


  * More reliable resume, fork, rewind and compaction, including after full-disk errors, damaged logs and retried responses
  * Queued messages are no longer lost when you edit them with ↑
  * Clearer errors for missing folders, unreadable terminals, damaged session-name databases and empty clipboards on Linux
  * Fixed `/side` and `/fork` after `/loop` jobs, `/compact` after retries, and Tab on plugin commands
  * The Python environment skill activates virtual environments correctly in `sh`
  * `muse serve` and SDK fixes for recaps, reasoning effort and post-compaction history


_December 8, 2026_
  * Press Ctrl+Enter while a turn runs to send your message at once, without waiting for the turn to finish
  * New quiet verbose-output choice in `/settings` hides finished tool rows, so a turn shows the model's messages
  * Auto-review covers more requests before asking you, including network, hook, and managed-policy approvals
  * Stronger sandbox and destructive-command protections, with clearer approval prompts
  * Sessions resume more reliably after crashes, compaction, and long background work
  * Subagents and workflows recover more cleanly from interruptions and report failures more clearly
  * Final answers are clearer and shorter, leading with the direct answer in plain sentences
  * Startup, session resume, and session hosting are faster and use less memory
  * Built-in skills are now individual plugins you can switch by their own id; the old `muse-core` switch no longer works
  * SDK clients get more tolerant schema handling and can fetch images returned by tools


  * The Python SDK can connect across an additive schema difference with a warning instead of an error, while breaking changes still fail
  * SDK clients can fetch an image a tool returned, as base64
  * Session logs can live in a custom folder while settings, memory, and other data stay in place
  * Structured questions include a row where you can type a direct instruction instead of choosing an option


  * File edits and writes show as one line by default; ctrl+o shows the diff, and `/settings` can restore the previous view
  * `/settings` now has a Theme row, `/copy` can copy one table as Markdown, and `/context` answers while the agent works
  * Background task rows show short descriptions, long answers show in full, and file links show readable labels
  * Code blocks, tables, quoted lists, and links render more reliably across terminals, tmux, and screen
  * In Ask me mode, commands that throw away local work or rewrite remote history ask for approval first
  * Auto-review handles routine package downloads, pushes to existing remotes, and background network requests with fewer prompts, while destructive and force actions still ask
  * When the approval reviewer keeps failing or stalls, approvals come to you sooner instead of waiting
  * Shell commands that start and end or wait for a job in the same command now run instead of being refused
  * Queued input, structured questions, permission changes, and double-check status are clearer while a turn runs
  * Several game and 3D skills are now off by default and can be turned back on individually
  * The TypeScript SDK exposes only its documented entry points; import from the package root
  * Session hosting reports token use, model settings, and rewind errors more consistently for clients
  * The model now reads each connected MCP server's startup instructions
  * Answers, reminders, and background notices name the relevant command, result, or remaining work more clearly
  * Agent guidance was tuned for clearer answers, safer test runs, and better handling of long-running work


  * **Security:** Recursive deletes of system or home folders, sandbox escapes through project hook folders, and unreviewed commands with the sandbox off are now guarded more strictly
  * Empty model replies, duplicate tool calls, dropped connections, and context overflows recover with a retry or a quiet end instead of failing the turn
  * Large messages and shell commands are bounded or refused cleanly, so they no longer break later turns or resume
  * Resuming sessions after crashes, compaction, damaged history, removed worktrees, or killed background work is more reliable and explains refusals better
  * Nested subagents and workflows no longer hang, lose results, hold slots, or report stale health after interruptions
  * Background commands, monitors, goals, and completion notices wake, report, and end more reliably
  * `muse exec` exits cleanly after background work, failed subagent starts, and completed runs
  * Permission profiles, network blocks, trust prompts, and sandbox errors explain what to do next
  * Choosing Unrestricted applies to the current session only and is no longer saved as the default
  * Plugin and skill settings, updates, reserved ids, hooks, and catalog descriptions behave more consistently
  * MCP sign-in, media attachments, video files, and tool-result images work in more cases
  * Windows fixes cover sandbox setup, output ordering, CRLF patches, home folders, protected files, and video
  * Model selection by display name or id works on first start, in workflows, and in subagent definitions
  * Compaction, context sizing, and long-session token accounting are more accurate
  * Terminal input, scrollback, resize, emoji, tables, and startup keystrokes render and behave more reliably
  * File edits explain UTF-8 limits, missing home folders, and protected paths instead of failing obscurely
  * Session hosting keeps answering during saves, lists and resumes more sessions correctly, and gives hosted agents the same web tools as the main agent
  * Hooks report the parent session, keep their reasons in the conversation, and show blocked-call reasons consistently
  * Worktree sessions get more checkout time, clean up harvested subagent worktrees, and leave fewer stray branches
  * Credentials in tool results stay redacted without hiding ordinary prose or code


  * Startup reaches the prompt sooner through faster skill, plugin, model-list, certificate, and session preparation
  * Resuming long or compacted sessions reads less history before opening
  * Sessions with many subagents, plugins, or earlier sessions start and report status faster
  * Linux sessions and sandboxed commands use less memory
  * Idle sessions use less CPU and disk while other sessions are open


  * On a compacted `session/read` or `session/resume`, a `prunedSubagents` entry now carries the subagent's own `subagentId` and, for a nested subagent, its parent's `parentSubagentId` when they are known, so a client can show a pruned nested subagent under its parent
  * `session/fork` takes the new session's `modelId` and `config` like `session/start` and `session/resume`, reports a refused model in `modelIdRefusal` and unapplied settings in `warnings` (experimental members)
  * When your account includes 3D generation, ask for a 3D model and Muse Code makes a GLB, FBX or USDZ file from an image


  * With the shell sandbox off, the session-start permission note now says a command can change any file this user can write, anywhere on this host, instead of claiming it can change any file on the host
  * Turning a skill on or off now saves it in settings under the skill's name (`bundled:<id>` for a built-in skill, `plugin:<plugin>:<skill>` for a plugin skill) and removes that skill's older entries, so the setting keeps working when a skill's files move; an older version ignores switches saved this way
  * An installed plugin that declares `replaces` on a skill entry now gets a warning naming the plugin and the field, and the field is ignored
  * The `session/goalChanged` notification now carries the goal's created and updated times after the agent's goal tools change it
  * `/resume` says how many sessions open in another Muse process it left out, and no longer reports "No saved sessions found" when those are the only ones
  * Built-in skills show as `bundled://skills/<name>/SKILL.md` instead of naming an internal package; old `bundled://muse-core/...` paths and settings keys keep working
  * The Python environment skill and the guidance that keeps a requested short answer short are now built-in plugins of their own, `python-env` and `guidance-match-requested-length`, so `plugins.activation` can turn each off by itself; settings that turn `muse-core` off still turn them off, and a plugin you install can no longer take either id


  * Read saved output of a background command even when its full command is also saved
  * On Linux, when a sandboxed shell command cannot start because an empty file such as `~/.config` sits where a directory is needed, the error now names that file and says to remove it and run the command again once no sandboxed command is running
  * Preserve quoted reference lines in background command text
  * When a long message with a video attached is shortened at compaction, its full text is now saved like any other long message, and the line naming the file says the video was not saved, as it already did for images
  * Task rows no longer show a stray output: or status: word when a command printed only a blank line
  * When the settings file cannot be read, plugins are switched off for that run unless a project settings file turns them on by name, so plugins you turned off cannot come back on with their hooks and connected servers
  * When moving MCP servers over from Claude Code or Codex, the agent now keeps `${VAR}` references in `env`, `url`, and header values instead of leaving the server out or asking you to paste the secret
  * When a shell command cannot start, for example because `zsh` is not installed, the error now names the program and folder that failed instead of only "No such file or directory"
  * The bundled Three.js and 3D visuals skills no longer recommend a shadow-map type that current three.js has deprecated, so scenes built from them keep soft shadows without a console warning
  * Inherited test settings no longer simulate a full disk or pause session history writes in release builds
  * On Windows, a clean `--worktree create` session worktree is now removed when the session ends instead of being kept after a "Permission denied" cleanup failure
  * On Linux or macOS, `--no-session-log` in the terminal or `exec` no longer creates empty `session-server` and `runtime` folders in your data folder
  * When a background command finishes after the turn ends and the agent's reply to its result is empty, the agent now writes a short final summary instead of ending with no answer
  * When the agent plans a design doc with the plan skill, it asks one open question per turn instead of up to three at once
  * When the agent queues a message for a subagent, the tool result now says the message was queued for the subagent instead of naming an internal tracking number the agent could mistake for the message's id
  * When `web_fetch` saves a binary file such as a PDF, its result no longer mentions a prompt the tool does not take
  * `muse exec` now also says at startup when your own user or project skill has the same name as a built-in skill, and shows the `bundled:<name>` id that still opens the built-in
  * When a goal is set, a subagent woken by its own background work no longer saves a broken checkpoint as it compacts, which could stop the session from reading the subagent and end an `exec` run with an error
  * Sessions now ride out a brief model outage inside the turn with a visible countdown instead of ending the turn
  * After a session is compacted a second time, the `prunedSubagents` list on `session/read` and `session/resume` shows a subagent that finished between the two compactions as finished instead of running, keeps a finished subagent whose spawn was recorded across the cut, and lists the parent of a pruned nested subagent so the nested subagent shows under it
  * Sessions served by `muse serve` now pick the approval reviewer's model as the TUI does, from the session's model and the model catalog, instead of always reviewing on the host's default model
  * On Windows, a too-large project or user `SKILL.md` warning now says how far over the limit the file really is, instead of always one byte over
  * A corrected call shows the success mark when its retry succeeded, and keeps the failure mark when the retried command itself failed
  * When you stop a shell command (Esc, or it hits its time limit) and its processes cannot be confirmed to have ended, the command still shows as cancelled or timed out, and now also shows `cleanup not confirmed: <reason>`, so you and the model know something it started may still be running
  * A resumed session whose compaction completed no longer shows a false "runtime closed before context compaction completed" error row beside it
  * `session/list`, `session/read` and `session/resume` count every turn of a session in `turnCount`, including a turn that failed, one that was interrupted and withdrawn, and one still running
  * `muse resume` explains when a session stopped during startup and no conversation was lost, instead of only reporting that no log was saved
  * A rewind no longer waits forever when the session it starts from is too busy to take it; it now fails after the request timeout
  * In `/subagents` and the subagent detail view, a subagent you stopped now reads `stopped` instead of `cancelled`, matching its work status
  * Older sessions no longer advertise command text as full tool output in the session protocol
  * With a Meta model and a model list to read, `muse serve` reports context usage against the window of the model it starts with, including a model the list does not show, instead of the default model's window or none
  * In `/subagents`, a nested subagent you stopped now reads `stopped` instead of `cancelled`, matching its work status
  * Reopening a session no longer says context compaction failed to complete when it finished
  * A `tbh serve` host started with `--no-session-log`, including `--listen`, no longer writes its exit record (`serve-exit.jsonl`) into your data folder; it still prints why it exited on stderr
  * On Windows, quitting tbh or finishing `tbh exec` now also ends the programs a background PowerShell session started (run without the sandbox), as it already did on macOS and Linux, instead of leaving them running
  * `muse plugins reject` on a plugin compiled into the binary (such as `foreign-script-guard`) with nothing to revoke now refuses (JSON error code `builtin-plugin-not-revocable`) and names the product gate and the environment variable that switch it off, instead of printing a count-0 rejection that changed nothing; bundled plugins such as `muse-core` keep the count-0 success
  * When a background command finishes and saving its completion notice to the session fails once, the notice now reaches the model on the next report; before, the model was never told the command had ended
  * Resuming a session whose earlier process ended while its MCP servers were starting now starts them again, instead of leaving MCP disabled and refusing turns when a server is required
  * After a subagent with follow-ups compacts its own history and the session is reopened, reading that subagent's result now returns its latest answer instead of saying the result is out of date; sessions saved by earlier versions still say it is out of date
  * Keep quoted error details out of resumed background command previews
  * `muse serve` sessions whose `run.toolset` names a goal or cron tool the session provides, such as `report_progress` or `cron_list`, now start instead of failing with an unknown tool names error
  * Long sessions with dense content, such as code or CJK text, now compact before they overflow the model's context window. The session no longer discards the provider's reported prompt size when the request offered no hosted web search
  * A device bridged in over the mailbox or remote attach no longer gets a shell or an `allowAll` session on the host; local clients are unchanged
  * After compacting, quitting and reopening a session, its Workflows stay listed in `/workflows` with their names, phase plan and agent rows instead of an empty list


  * A session started over the session protocol in a workspace scans the installed plugins one time fewer, so it is ready sooner when many plugins are installed
  * A new session started over the session protocol in a workspace no longer scans the installed plugins again just to resolve its developer instructions, so it is ready sooner when many plugins are installed


  * `exec --list-models` prints the model IDs your provider offers, one per line, so a mistyped `--model` is recoverable without leaving the terminal
  * A slow MCP tool call can move to the background with Ctrl+B or when you send another message, and its result joins the conversation when it finishes


  * The skill and verify reminders are now off by default, so turns end without the verify check's wait and sessions spend fewer tokens on skill suggestions. Turn either back on in `/plugins` or by setting `plugins.skill-reminder.enabled` or `plugins.verify-reminder.enabled` to `true` in `settings.json`
  * Long command output now reaches the model in the same `<persisted-output>` or `<truncated-output>` block, showing its start and end and the size of the part left out
  * Long output from file reads, searches and other tools now reaches the model as a short `<persisted-output>` block that names the file holding the full output, or a `<truncated-output>` block when nothing could be saved
  * Settings, managed skill files and enterprise allow and deny lists accept a built-in skill's `bundled:<id>` name and its older spellings, and a skill named in `allowed_identities` is admitted whatever `allowed_sources` says (an older spelling there names only the built-in skill, never a user skill of that name, while in `denied_identities` it refuses both); name a skill there to keep it available whatever its source. A managed skill file that names one skill twice (two spellings, or a plugin skill's `plugin:<pkg>:<skill>` id beside its path) is kept: matching values apply, and conflicting values turn that skill off with a warning naming both keys. Turning a built-in skill on or off, or resetting it, removes the other spellings of it from that settings file
  * Resuming a session that ended without a clean exit now shows the abnormal-exit warning even when Muse was started again in between
  * `muse trace inspect` says when a session log holds no per-lane samples for a request, and still checks the request against its replay
  * When a shell command runs without a Git directory that was swapped for a symlink, the agent is told which directory moved and how to make it usable again
  * Background command notices, Monitor events and fetched web pages that had to be cut now name the saved full output in the same `<persisted-output>` block
  * After a long conversation is compacted, the commands it keeps from earlier work are real commands, not file or log lines that only mention a command word mid-line; commands the agent ran itself are left to the written summary
  * `muse plugins validate` and `muse plugins install` now say a plugin manifest's `formerUnits` field is ignored (`ignored-former-units`), because only plugins that ship in the product can take over a former plugin's settings; the plugin still installs and its skills and hooks still work
  * When you name a skill by its short name and only an installed plugin shares that name with a built-in skill, Muse opens the built-in skill instead of asking you to choose
  * When your own user or project skill has the same name as a built-in skill, the TUI says so at startup and shows the `bundled:<name>` id that still opens the built-in
  * `muse plugins inspect` lists each built-in skill by the id the skills list uses, such as `bundled:plan`, instead of a plugin-qualified id


  * **Security:** Goal cards no longer print raw terminal control sequences hidden in goal text
  * **Security:** Writes to `~/.npmrc`, `~/.pypirc`, `~/.docker/config.json` or `~/.kube/config` now ask for approval before Muse changes them
  * **Security:** Installed plugin hooks ask for review again when an update changes the code they run, and hooks you approved before this release ask once more
  * The `run.usage` line of `muse exec --json` now counts every model call of the run; after a context compaction inside the run it counted only the later calls. When exec cannot count the whole run, it leaves the line out and prints a notice to stderr
  * When a new session's log is deleted while the session starts, the start now stops and says so, instead of writing a new log without the session's permission settings that a later `--session-id` run would pick up
  * Long sessions that run many Workflows no longer stop saving checkpoints: once a Workflow has ended, its finished subagents drop out of the saved session instead of being carried in every later checkpoint
  * `muse serve` now applies `-c` overrides such as `-c model_catalog=[]` to the model list it serves, not only when `--preset` is given
  * A session can still message another local session after an earlier session that messaged it from the same app has closed
  * Stopping a run or subagent just before its tool calls start, with a `PreToolUse` hook configured, now ends it as cancelled instead of failed with "tool batch ended without result"
  * A forked session hosted by `muse serve` no longer loses its own earlier turns from what the model sees; from the fork's third turn on, the model was sent the turns inherited from the parent, the fork's first turn and the newest message, but none of the fork's turns in between
  * In a sandboxed shell under the ProxyOnly network mode, an approved plain-HTTP request to a server that closes on an early client half-close now receives that server's response instead of an empty reply
  * The web3d skill's page checker takes phone screenshots at device scale 1 on a software renderer, so they time out far less often
  * Listing sessions no longer hangs when the session index is upgraded in the middle of the request
  * Starting Muse no longer writes into your earlier sessions' files, so a session that a file-sync tool copies between machines is no longer refused with "the session log was replaced by another file outside Muse"
  * A terminal or `tbh exec` session started with `--no-session-log`, including a read-only resume, no longer writes the built-in skill and plugin caches into your data folder; it reuses them when they are already there and otherwise keeps a temporary copy that is removed when it exits
  * On Windows, symbols such as ✓, →, € and —, combining accents, emoji joiners and variation selectors are no longer dropped from what you type or paste into the composer
  * On Windows, a corrupt session index is now set aside and rebuilt from your session logs, so `/resume` stops scanning every saved session each time it opens and you no longer have to delete the file by hand
  * On Windows, `--worktree create` now creates the session worktree instead of failing while Git writes the new worktree's `.git` file
  * On Windows, when the agent tries to read a folder as a file, the listing command it is pointed to now works for folder names with spaces, quotes or non-ASCII characters
  * Reopening a session no longer leaves out a turn that started while a session checkpoint or a context compaction was being saved
  * A Workflow agent or an Auto-review reviewer that has stopped responding is now ended 30 seconds after it is cancelled, instead of staying open indefinitely
  * A command or MCP server that a session starts and leaves running can no longer stop `muse serve` or `muse acp` from indexing history for rewind
  * A turn waiting on a monitor or background task no longer wakes for an update the model already received
  * When a turn dies unexpectedly while a tool call is still starting, that tool task now ends as failed instead of staying open forever
  * Sessions that switch model providers keep working after a crash resume; sessions saved by earlier builds are unchanged
  * Pressing Esc right after sending a prompt in a long session no longer shows the prompt in the composer and above the status row at the same time
  * Nested subagents report their true depth in the subagent roster and in subagent items, so a grandchild no longer reads as a direct child
  * Resuming a session no longer shows a false "runtime closed before context compaction completed" error after a `/compact` whose result could not be saved
  * When a streaming endpoint answers with no Content-Type header at all, the run now keeps retrying briefly before failing, matching how a transitory proxy rewrite of the header behaves; a page explicitly labelled with a non-SSE content type still fails at once
  * Stopping a Workflow at the moment it finishes no longer leaves it shown as `unresolved`
  * `exec --json` lines now carry a unique `id` and the real `recorded_at` time instead of the same placeholder ids and fixed 2026-06-04 times in every run, so scripts can join and time runs from the JSONL output
  * A `!` command that ends while the session finishes an automatic context compaction in the background no longer fails and loses its output when a tool hook ran for it
  * When the model service is overloaded (HTTP 503) or times out (HTTP 504), the first retry, and any retry wait the server does not set, now varies a little between sessions, so fewer sessions retry at the same moment and pile onto a service that is already busy
  * A fork or side chat of a compacted session hosted by `muse serve` now starts from everything the session did after the compaction; a fork could be sent a redundant note restating its delegation settings, and in rarer cases a fork or side chat started without the session's newest turns
  * After a context compaction in a session that does not write its own session log, a repeated subagent start no longer fails its lookup of the first start
  * Forked conversations preserve accepted followup turns
  * Automations that saved a subagent result the app could not finish storing need a newer app version to resume
  * Large images returned by MCP tools are now resized and re-encoded the same way as images read from files, so a few big tool images no longer make every later request too large
  * The queue key now keeps command intent when the command trigger is remapped, so a remapped exit or clear during a run acts as the command instead of queueing its text
  * Preserve exit status and output in notifications for long background commands
  * When a Workflow subagent's run fails after it has completed model calls, the tokens of those completed calls now count in the Workflow's token total and against a token budget you set
  * A shell command that fails with sandbox guidance longer than the output limit keeps its saved output and reports that the message was shortened
  * After a crash, when the session could only reopen from its last checkpoint, the startup notice now lists the tool calls and `!` commands the resume had already cancelled before it fell back to that checkpoint
  * When a new session's log is deleted while a client starts the session through the session server (`session/start`), the start now stops and says the log was deleted, instead of writing a new log without the session's permission settings
  * When settings.json cannot be read, skill activation defaults to off for that run instead of silently re-enabling skills the unreadable file had turned off
  * `/compact` in a session whose latest turn included a pasted image now compacts the conversation instead of refusing it as an invalid target
  * A full-context fork taken after switching model providers keeps working; forks saved by earlier builds are unchanged
  * On case-insensitive mounts such as WSL2 DrvFs, Muse's file tools now resolve protected files like `auth.json` and `trust.json` to the file they actually name, so opening the same file through a differently-cased path (for example `MUSE/auth.json`) is denied just like the exact spelling; a sandboxed shell refuses to start when a denied file lives on such a mount, because no path mask can cover the alias
  * The TUI no longer stops reading keys and drawing while the subagent workspace check waits for a session record to reach a slow disk; on a busy machine this froze the TUI for seconds at a time during turns and subagent runs
  * A session started with `/new` or `/clear` now saves session checkpoints; before, it saved none, so reopening it after a context compaction read its whole history
  * When hooks stop a turn on more than one tool call of a batch, a stop on a call that a `PostToolUseFailure` hook corrected with `updatedInput` no longer replaces the stop reason of an earlier call
  * Auth and trust file locks now sit beside the resolved write destination, so a symlinked auth.json or trust.json shares one lock across every spelling instead of two


  * A hook from a settings or hooks file that runs when a session starts, resumes, clears, compacts or forks no longer leaves a record in the session log when it exits 0, writes nothing but whitespace to stderr and adds or changes nothing (no context, system message or error); any other run of these hooks is recorded when it ends, and runs of a plugin's hook at these events are recorded as before; plain text that a hook prints to stdout when a session starts, resumes, clears, compacts or forks, or when a subagent starts, becomes context, so that run is recorded
  * Session logs on disk are smaller, because each model request now writes a shorter trace entry
  * Starting a new turn in a long session no longer re-reads the records of every earlier turn
  * A `Stop` hook no longer leaves a record in the session log when it exits 0, writes nothing but whitespace to stderr and adds or changes nothing (it does not keep the turn going, add a system message or fail); any other run of a `Stop` hook is recorded when it ends


  * Context compaction now writes its summary from the same conversation and prompt cache the model was already using, and the summary keeps a list of the messages you sent, with a file holding the full text of any long message it shortens
  * The TypeScript SDK can refuse to connect to a host whose protocol schema moved by a declared breaking change: pass `refuseDeclaredBreakingSchema: true` when spawning; by default the connection goes ahead and `classifyServedSchema(initializeResult.schema)` names the mismatch's tier


  * Session protocol completion and shell items can include `terminalRowBeforeItemId` to preserve completion order
  * The session language guard now also checks the text in todo lists and plan updates, PowerShell and monitor descriptions, user-input questions and options, workflow names and titles, subagent messages, Task descriptions and prompts, memory descriptions and artifact labels, so a slip into another script there is corrected like visible answer text
  * A Muse build older than this release cannot open a chat while it holds, in the part of the chat the build reads, a message in which a newer build told the agent about a change to the machines the chat runs commands on, or delivered the result of a command on another machine late. Such a chat was connected to another machine before. Updating the app fixes it; other chats are unaffected
  * Goals accept an honest report when your own settings put a numeric target out of reach, and no longer count an unmentioned test in the workspace as part of the task
  * The built-in plan, git and test-writing skills give more precise guidance on reusing shared code, reading files at a requested commit or branch, which commits count as yours, and tests a request never mentioned
  * When a new program leaves open whether to use a local model or a paid hosted service, or which platform it runs on, Muse Code suggests clarifying the requirements first
  * When the shell sandbox is off, the session-start permission note now tells the agent to run downloaded or generated code as an unprivileged user or inside a full sandbox, because a temporary HOME, working directory or TMPDIR does not contain it
  * The one notice for a background command still running after 30 minutes now tells the agent, when the task has a time limit, to save its best result where the task asks for it before waiting any longer
  * Session-message history database files that earlier versions left in session folders are removed in the background, which frees disk space
  * Muse now removes the saved history that an older Muse version kept for a session once that copy has gone 7 days without a write and no Muse has the session open, which used to stay on disk


  * After reopening a session that has saved developer instructions with no `run.developer_prompt`, `/compact` measures its token budget on the instructions the turn used instead of falling back to a guess
  * Keep interrupted command recovery status visible in reopened sessions
  * `/compact` no longer answers "no compactable run is available" right after a turn in which the conversation was compacted automatically
  * `/compact` works again on a turn whose request still carries a reminder from an earlier turn, instead of answering that no run can be compacted (forked and side-chat sessions are not covered yet)
  * The todo reminder no longer gives the agent advice about a todo list it has already updated; the next check reads the current list instead
  * A long turn with many finished tasks no longer reads those tasks again at each context compaction
  * Reopening a session that was rewound to the first turn after a compaction, or a branch that starts there, now shows the conversation up to the compaction and the divider, instead of the summary as a prompt and the earlier turns copied below it
  * A scheduled task that the session accepted after a slow handoff is counted as delivered instead of recorded as skipped, so a repeating task's run count and last-run time stay right
  * Pausing a workflow now stops a no-deadline (`persistent`) monitor that one of its agents started, so the paused agent reports as cancelled right away instead of waiting until the watched command exits or the session ends
  * A session resumed over `muse serve` keeps the web-search mode it recorded instead of coming back with web search turned off
  * `muse exec` now honors `plugins.activation`: a plugin turned off, including `muse-core`, no longer adds its skills to the run
  * When a session's `developerPrompt` is replaced on resume, subagents started after that now use the new text instead of the text the session started with
  * `muse serve` no longer refuses a model that `model/list` offers (or accepts one it dropped) when its startup catalog refresh finished before the server installed its catalog
  * `code_wait` on a backgrounded cell returns the completed result instead of refusing the wait as unknown or already consumed
  * A shell command that would delete the folder a background command is still running in is now refused, and the refusal names that command and how to stop it
  * On Linux and macOS, a too-large `SKILL.md` warning now says how far over the limit the file really is, instead of always one byte over
  * After a run restarts inside a session, the TUI no longer replays the earlier attempt's hook notices, delivery wait and interrupt notice from the re-read history, no longer counts the earlier attempt's output as the new attempt's, and keeps the row of a prompt submitted during that re-read, so an expired hook notice does not reappear, a fresh interrupt notice is not spent by an old terminal, and a stopped automatic compaction is not restarted by the earlier attempt's install
  * Reopening a session whose automatic compaction finished after your next turn now shows your turns in order above `earlier conversation restored from checkpoint`, instead of moving an earlier turn below it
  * Muse shows the model's progress text beside its tool calls again on models whose server drops it when reasoning summaries are requested; that session stops asking that model for summaries after the first such response
  * Resuming a V1 Workflow that started before you compacted the session now explains that Muse reads only the history from that compaction on, instead of saying saved history is missing; such a run still needs a fresh start, and the session stays usable
  * Reopening a session no longer leaves out a turn that came after a context compaction and reused the same rules or instructions as the compacted turn
  * When the model service briefly reports that it is overloaded, the first retry now comes after about a second instead of stalling the turn for a full minute
  * In a `--yolo` session, a question the agent asks while it keeps working now lists its choices in the transcript, so you can see and type an answer without first pressing ctrl+q
  * Prevent a stalled notice check from withholding a completed CLI run result; warn once when the check times out
  * A recap requested through the SDKs after a background task, monitor or scheduled task finishes now summarizes that work instead of your earlier message
  * After a rewind, quitting prints the resume command for the new conversation, and a lost session host names that conversation instead of saying to start again
  * A malformed or unreadable approval policy file is named by its path in the startup refusal, so the file to fix or delete is clear instead of only a line and column
  * Closing the `/resume` picker's Ctrl+T transcript preview no longer expands the selected row as if Ctrl+E had been pressed
  * Reopening a session rewound to the first turn after a compaction (or a branch that starts there) keeps showing the conversation up to the compaction and the divider; the first refresh after the reopen no longer brings the summary back as a prompt with the earlier turns copied below it
  * The `--reasoning-effort` help in `muse --help` and `muse exec --help` now names the default: high (or the top served tier)
  * Resuming a forked session no longer leaves its saved view permanently unavailable when the fork's own log carries a record this build cannot read
  * While a turn is running, Tab on a slash command such as `/exit`, `/logout`, `/model` or `/usage` runs the command the way Enter does instead of sending its text to the model as a queued message
  * A finished `bash_input` call's transcript row now names the shell session it acted on (`Sent input to bash`, `Resized terminal bash session`) instead of a generic `tool operation` subject
  * The refusal for a malformed or unreadable approval policy file now says what to do next: fix the file, or move it aside to start with no saved approval rules
  * Starting a session worktree whose branch is already checked out in another worktree now fails with a clear message that names the worktree holding it, instead of a generic setup failure that quoted raw Git output
  * In a workspace you have not trusted, sessions started there (including `muse serve` sessions, and after a resume) now send your user rules file (`~/.claude/CLAUDE.md` or your own config-directory rules) on every turn, not just the first; project rules stay out as before
  * A workflow recovery that resumes inside a retained session worktree reads that worktree's project MCP configuration again, so user and plugin MCP servers stay available during the recovery instead of all being withheld
  * `muse plugins validate` and the plugin install report now name the hook file that holds a hook defect (an unsupported event, a malformed handler or an ignored `silent` key) instead of the manifest that points to it, so the reported path is the file to open
  * After a context compaction, a child agent that finished its work and was then closed is listed as completed instead of failed in the session's earlier-history roster
  * After you restart a Workflow child with `r`, the agent you are talking to is told which child you restarted and on which attempt it finished, instead of learning it only from the child's own words
  * After you cancel a Workflow, the agent is told what the children that had already finished found, instead of reporting that nothing came back
  * `muse trace inspect` no longer reports a byte difference caused by tool names for a request that replays earlier tool calls; sessions recorded by an earlier version still show it
  * On Windows, sandboxed shell commands in `muse serve` and `muse acp` now run once sandbox setup is complete, instead of failing with "setup has not run", and `muse serve` reports the sandbox as available
  * The session uptime that `muse export` reports now covers the whole Muse process, including startup and resume, instead of restarting for each session
  * After a rewind that keeps a background task running, the new conversation no longer lists that task as a running row under the prompt
  * A subagent whose finish fails no longer writes its diagnostic over the composer while the TUI owns the terminal; the parent conversation shows the same notice a settlement failure shows, and the line still appears on redirected stderr and in the local trace
  * A running command whose output so far is only blank lines no longer shows the word `tool:` as its output; the row keeps its hint until real output arrives
  * `-c` settings overrides, MCP servers included, stay applied after `/new` and `/clear` instead of vanishing with the first fresh session
  * A session worktree created for an id whose branch already exists refuses an explicit `--worktree-base` that is not that branch's tip, naming the branch and the ways on, instead of starting on the branch and dropping the flag
  * A session hosted by `muse serve` numbers its context-pressure warning under the configured compaction thresholds and context limit, as the terminal does
  * The suggestion to clarify a new program's requirements first no longer stops a run that has no way to ask a question
  * `muse exec --json` no longer cuts its output short when many records were still unwritten as the session finished; the lost lines could include a later run's result, and the exit status then came from an earlier run
  * After you exit while a subagent is still running and later resume the session, the agent is told the subagent was cancelled and the transcript shows its finished row, instead of the subagent silently vanishing
  * On Windows, stopping a background PowerShell session run without the sandbox and without `tty` now also ends the programs it started, including after its shell already exited
  * A chat started with `/fork` now shows how long each copied tool call took, instead of 0s
  * In a resumed session, a turn started after the resume that stops unexpectedly or is force-stopped after an interrupt is now closed properly, instead of leaving the session refusing new turns with a "saving failed" message until restart. A turn can still leave the session that way if it was sent while the previous turn was still finishing or just after it ended, was queued behind other input, received a further message before it began, stopped before it began, or was carried over from before the resume
  * After you replay a finished Workflow, a rerun agent's conversation keeps showing its attempt number (for example `attempt 2/2`) instead of `attempt 1/1`
  * On Linux, a sandboxed command now finds its placeholder registry once, so a per-user runtime directory that appears while the command is starting no longer leaves one of its denied paths unprotected or refuses another sandboxed command of the same user
  * Session protocol resume errors no longer claim a repaired log was unchanged


  * A hook that runs after a tool call, after a batch of tool calls or when a subagent starts no longer leaves a record in the session log when it exits 0, writes nothing but whitespace to stderr, returns no system message, has no error and has no effect, even if it prints to stdout, so sessions with many hooks take less disk; any other run of these hooks is recorded when it ends
  * A hook that runs when a prompt is submitted no longer leaves a record in the session log when it exits 0, writes nothing but whitespace to stderr and adds or changes nothing (no context, block, rewrite, system message or error), so sessions with many prompt hooks take less disk; any other run of these hooks is recorded as before
  * Long sessions use less memory, because each event record the live session keeps in memory is smaller
  * Resuming a long session that was never compacted peaks at less memory, because the decoded copy of its log is released before the session's state is rebuilt
  * Long sessions use less memory, because the subagent view no longer remembers every event it has shown
  * A session started in the terminal or with `muse exec` takes less disk: its history for the desktop app is built the first time the desktop app opens the session instead of being written at every turn (until then the desktop app shows no history for a session a terminal still has open)
  * Long sessions use less memory, because the display no longer carries its journal of earlier turns' task activity into each new turn


  * Sessions take less disk space: Auto-review no longer saves a separate log file of the reviewer's own conversation. To keep those logs, set `approval_judge.child_session_log` to `"retained"` in `settings.json`


  * On Linux, a sandboxed command whose placeholder bookkeeping was lost no longer leaves an empty placeholder folder in your project once the command sharing it has finished
  * If the session log can't save a new session's first model request, the turn now stops with a retryable storage error instead of calling the model; the request is saved once the write succeeds
  * Cancelling a workflow no longer reports a child's own task as one of that child's killed background tasks
  * In an untrusted folder, `muse exec` now says that project MCP servers in `.mcp.json` were not loaded and how to load them, and `muse mcp list` says why and how to load them
  * Restarting a session no longer drops its most recent turn when that turn repeats the instructions or rules of an earlier, finished turn
  * A side chat opened through `muse serve` or the TypeScript and Python SDKs now starts empty instead of showing the turns of the conversation it came from (side chats opened before this update still show those turns and, while open, count them in the session list)


  * A metadata-only `session/read` or `session/resume` (`excludeItems`) does less work on long sessions; a session whose saved history is over the read cap now gets its pending requests and last turn back instead of `noneReason: "projectionReadLimit"`
  * A `session/read` right after `session/resume` no longer reads the whole log again for a session that never compacted; it reads only what the resume added
  * Resuming a long session without a saved checkpoint uses less memory while it starts, because the records it starts from are no longer copied once for each part of the session that reads them


  * The TypeScript SDK can cancel or time out `MuseClient.spawn` with a `signal` option, for example `AbortSignal.timeout(10_000)`; a host that never finishes starting is shut down instead of left running
  * The TypeScript SDK types `command` and `request` from the protocol schema, and a raw connection gains `addNotificationListener` for typed per-method notifications: results are typed, and a call whose params do not match a listed method's type is marked deprecated, ahead of becoming a compile error in a later release; so is a method name that mixes listed and unlisted names, or a generic one on a raw connection (widen it to `string` to keep sending it untyped)
  * `/resume` now marks sessions that need your input and updates them live
  * In the TypeScript and Python SDKs, `session.events({ subagents: true })` (Python: `session.events(subagents=True)`) also streams what each sub-agent does, step by step, tagged with the sub-agent it belongs to
  * Start Muse with `MUSE_SHELL_DROP_META_API_KEY=1` (or `true` or `yes`) to keep your `META_API_KEY` out of commands the agent runs, `!` commands and Monitor commands; a session on an already running Muse server follows that server's setting, and a Muse started by one of those commands gets no key from them
  * In the TypeScript SDK, `session.reload()` catches up a session the host unloaded while idle, keeping its state, handlers and pending turns instead of starting a new session
  * The `run.system_prompt_append` setting adds your text after the built-in system prompt instead of replacing it (up to 64 KiB). A session can also set its own value, and it keeps that value when it is resumed or forked


  * When your session language pin is English and Muse's visible output slips into another script, the harness now retries with a correction restating the pin (up to two corrective retries per response step, then the last attempt is delivered as-is) instead of re-issuing the identical request once
  * `prompt.surfaces` settings can now also turn off the five context statements that were always kept (workspace root, permission mode, sandbox policy, capability policy and code-mode profile); turning one off changes only what the model is told, never the sandbox, approvals or tool access it describes
  * When Muse deletes a session, at `session_retention_days` expiry or when it cleans up an empty session, it also removes the saved history that other Muse versions kept for that session, which used to stay on disk
  * A plugin reminder's instructions file can now be up to 32 KiB instead of 16 KiB; a larger file is still left out with a diagnostic
  * Muse keeps your session language pin across context compaction: a session that established or requested a language before compacting keeps it on later turns, instead of re-deriving it from the post-compaction messages alone
  * Prepares saved chats to store an "allow for this session" choice for commands that run on another machine: a version that reads these records refuses one with a field it does not know instead of reading a narrowed permission as a wider one; no chat contains them yet
  * The session index now caps its write-ahead log at 256 MiB by default, so the log stops growing past that size on always-on machines and listings stay unchanged
  * The away recap now appears when you come back to a session with just one message, and again after a background result adds new replies, instead of waiting for two more of your messages
  * The "Worked for" line now also appears after a turn started by a background result, such as a finished background agent, a scheduled task or a goal
  * On Windows, when a command fails because PowerShell has no Unix command such as `head`, `tail`, `grep` or `wc`, the result names the PowerShell command to use instead, so the agent fixes the command in one step
  * Chats from automated evaluation runs now keep a record of how each run was set up; earlier versions skip that record, and much older versions may refuse new prompts in such a chat after switching models; updating fixes it


  * **Security:** A Git directory swapped for a symlink during a session is no longer writable through the link; shell commands run without it
  * **Security:** On Linux, the environment of a sandboxed command no longer appears on bubblewrap's command line in the unrestricted network mode, where any process on the machine could read it with `ps`; the command receives the same environment as before
  * **Security:** On Windows, where the drive supports file permissions, `auth.json` and `trust.json` are now created so only your account, SYSTEM and Administrators can open them, instead of inheriting the folder's permissions. Each Windows account needs its own config folder (set `XDG_CONFIG_HOME`); if another account can no longer open the file, delete the file and sign in again
  * After an automatic compaction, `contextUsage` now reports the compacted context instead of the run's summed tokens, so a session-protocol client's context meter drops as soon as the compaction installs
  * After you pause and resume a Workflow, a rerun agent's conversation now shows the same attempt number as its card (for example `attempt 2/2`) and lists the earlier attempt, instead of `attempt 1/1`
  * Cancelling a workflow no longer tells the model that an agent which had already finished has no result
  * Reopening a chat after it compacted no longer marks a finished subagent's kept worktree read-only with a startup warning when the compacted chat still mentions that subagent; it is handled as it would be without compaction
  * After the disk fills while a message to a subagent is being saved, the session keeps saving checkpoints once the disk frees, instead of skipping them until it is reopened
  * The agent replies before it starts a background workflow, instead of ending its turn with no answer
  * A reply that a Monitor event started now keeps its dim source label row when the reply streams in over several seconds, not only when it arrives all at once
  * Cancelling a whole Workflow now shows "Stopped with the workflow before this agent finished." for each agent that was still running, instead of an empty outcome with no reason
  * `muse serve` now answers a turn start or steer that takes more than 30 seconds to acknowledge with its real result, instead of an internal error while the turn still runs
  * In `muse serve`, the model list row for a `--model` choice that no catalog lists now names its provider's profile, like that provider's other rows
  * The context meter now follows the selected model's limit when switching between cloud models
  * A session created by a `muse serve` host now records which build created it, so `/export trajectory` for such a session carries `session_build`
  * After the disk fills while a message to a subagent is being saved, retrying that message no longer makes the session skip every later checkpoint
  * Reopening a session no longer leaves out a turn that reused the same rules or instructions as a turn from before a mid-session checkpoint
  * A turn with hundreds of tool calls no longer stops a session's saved view from updating, which left the view unavailable after the session was resumed
  * In a session log written by an older build, a tool call that had returned its result before a crash keeps that result in the session view instead of having it replaced by the crash notice
  * When a settings or trust file cannot be used — malformed JSON, a directory in its place, or an unsupported version — the error now ends with a `Recovery:` line naming the file and the next step, instead of leaving the start at a dead end
  * On Windows, stopping a terminal-mode (`tty`) PowerShell session run without the sandbox, after its shell already exited, now also ends the programs it left running
  * The resume picker no longer re-reads and re-derives every session row on each refresh when the sessions folder path is not valid UTF-8
  * On Windows, cancelling a `!` shell command now also stops the programs it started before it shows as cancelled
  * The TypeScript SDK now reports a `muse serve` exit even when a process it started still holds its output, instead of waiting forever
  * In the TypeScript and Python SDKs, `session.events()` no longer repeats an event after the SDK fills a gap in delivery (or, in TypeScript, after `session.reload()` replays it), and an event stream now ends when the client closes instead of waiting forever
  * `/compact` works again in a chat that was started with developer instructions and reopened by a terminal without a `run.developer_prompt` setting, instead of answering that no compactable run is available
  * The start refusal for an unreadable `settings.json` now names its recovery on the next line (make the file readable with `chmod u+r` or remove it, or move a regular file out of the config directory's place; an absent `settings.json` runs on defaults)
  * After you pause and resume a workflow, its elapsed time no longer jumps back or restarts at zero, and agents that finished before the pause keep counting and keep their model, tokens and time
  * Status, usage and MCP cards keep their right border in line when a row holds Arabic text with a lam-alef pair
  * A named Workflow agent keeps its name after it starts, so editors connected through `muse acp` no longer switch its line to the agent's id
  * Forking a session after a background monitor wake no longer carries the parent session's startup context into the new session beside its own
  * `/new` and `/clear` no longer exit to the shell when the previous session is still closing
  * On Linux, a sandboxed command started without `XDG_RUNTIME_DIR` now finds `/run/user/<uid>` and shares the placeholder registry with commands that use it, so another command of the same user cleaning up at exit no longer lifts its denied path
  * After the disk fills while a subagent message is settled, closing that subagent no longer makes the session skip every later checkpoint
  * Stopping a Workflow from the Tasks drawer or `/workflows` now tells the agent you stopped it and not to relaunch it, instead of saying the runtime cancelled it
  * On Linux, an empty placeholder folder no longer stays behind in your project when two overlapping sandboxed commands block the same missing path
  * On Linux, a sandboxed command whose `XDG_RUNTIME_DIR` is set but empty now shares the placeholder registry under `/run/user/<uid>` with the other commands of its user, so its exit cleanup no longer lifts a sibling command's denied path


  * On Linux, memory freed by a compaction or a resume returns to the system within a few seconds instead of about half a minute
  * Sessions take slightly less disk space: the skill reminder no longer saves a decision record when it finds nothing to suggest, so `muse exec --json` no longer prints that line
  * An idle session uses less CPU keeping its saved-session list current: each check reads a saved session's file details once instead of three times
  * A long session keeps less in memory for shell commands and Monitors that have finished
  * Session logs are a little smaller: a model call and a background reminder no longer write a `scheduled` record, so `muse exec --json` no longer prints that line for them


  * A chat started with `/fork` no longer sends the model the original chat's startup context, such as its skills list and session id, beside its own after a reply in the original chat wrote a message before using a tool


  * The TypeScript and Python SDK clients can now hear every notification, rejected messages, and the connection closing through `onNotification`/`on_notification`, `onProtocolError`/`on_protocol_error`, and `closed`


  * Over the session protocol, a session can now stop a background command that a subagent at any depth below it started, not only one its direct subagents started
  * A `session/start` sent to `muse serve` can now mark the new session as a `/clear` with the optional `clear` field, so its `SessionStart` hooks get the `clear` source


  * A `goal/pause` or `goal/clear` sent over `muse serve` while the goal's turn is running now reaches that turn, so the model stops working for the paused or cleared goal instead of carrying on until the turn ends
  * On Linux, a sandboxed shell command keeps a deny inside a missing protected folder such as `.git` even when another sandboxed command in the same workspace cannot see its sandbox records, for example because the two use different runtime directories
  * At start, a key in `tui.keymap` for an action that your build does not have no longer resets your other custom keys. The build ignores only that key and shows one notice that names it
  * Asking the `search` tool for files by name now lists the matching files instead of returning nothing
  * In `muse exec`, a persistent Monitor started after the run has answered is refused with a reason instead of starting and being stopped again, and the stop notice for a persistent watch at the end of the run now says why it stopped
  * Report environment errors when the bundled Linux sandbox cannot start a command


  * A session that has started many subagents uses less memory, because fewer copies of each subagent start record are kept in memory
  * Long sessions with many tool steps use less memory, because watching a task or a run for new records no longer sets aside room for a thousand records in advance
  * Long sessions use less memory after a compaction, because the subagent view no longer keeps every earlier event


  * Sessions take less disk space: the goal reminder no longer saves a separate log file for each check. To keep those logs, set `plugins.goal-reminder.child_session_log` to `"retained"` in `settings.json`
  * Sessions take less disk space: the verify reminder no longer saves a separate log file for each check. To keep those logs, set `plugins.verify-reminder.child_session_log` to `"retained"` in `settings.json`


  * Reading an image file or getting an image from an MCP tool no longer breaks the session on a model that cannot view images; the result says the image was not attached
  * Agent sessions in editors warn when the session can no longer be saved
  * `muse exec --json --image` now labels each attached image `[Image #N]` in the prompt, as `muse exec --image` without `--json` already does
  * Answers in French, Spanish, German, and other non-English languages are no longer discarded and rewritten when your first message is short; Muse sets English as the session language only when your messages use common English words or you ask for English


  * A session that has compacted no longer re-reads its whole session log in the background after a compaction


  * The session protocol gains an experimental `subagent/workStop` request that stops a session's subagents the way the terminal UI's own stop does, so the agent is told the user stopped them
  * Session-protocol clients get a `subagentResult` item each time a session consumes a subagent's result, at that point in the session, with the result's status (`completed`, `failed` or `cancelled`) when the view saw it, so a client can show each finished subagent where its parent read the result
  * TypeScript SDK: `FoldExtension` hooks observe custom notifications in the session fold and host-wide events
  * In the TypeScript and Python SDKs, `session.events()` streams what each incoming event changed in a session, so a client can update its view incrementally
  * The TypeScript and Python SDKs add `MuseClient.request` for queries the client does not wrap, and `command` and `request` send experimental methods when the client is spawned with `experimentalApi: true`
  * A `subagent` item's `result` in the session protocol now carries `superseded: true` once the subagent started a newer attempt after that result, so a client can take the subagent's status from its control state


  * Muse asks you right away, before the other steps, when a network policy refuses a download a step needs, instead of probing other sources or naming the block only in its final report, builds and tests on the up-to-date branch when your checkout is behind and its build fails, keeps working until a fix the failure output names is applied or offered, and makes browser app forms return their result from your own click instead of waiting on a background step
  * A Muse build older than this release cannot open a chat that a newer build connected, or tried to connect, to another machine to run commands there. When such a chat is resumed by id or chosen in the session picker, that build may instead start a new local chat on its own that reads the old chat's log and continues the work on this machine; update the app before reopening the chat, because that work may have been written for the other machine. Other chats are unaffected
  * Browser games follow the stack the request names instead of always using plain HTML files
  * When a turn does not fit the model's context window, the message now says you can start a new session
  * Session-protocol clients: view cursors are now minted in the `v10:` spelling; a cursor in an older spelling is refused once with the standard "reopen without a cursor" guidance, and a view cache saved by an older build is rebuilt on first use, so no client silently skips or misreads events
  * Shell commands sandboxed on macOS can look up the current user name, so ssh works as it does outside the sandbox
  * Session listings now run in two phases by default, so a long listing no longer holds the session log open while it runs; listings are unchanged, and logs that are already very large do not shrink yet
  * The agent asks before changes you did not request: putting what it built on your PATH, replacing or shadowing a command already there, editing shell start-up files, or installing a background service
  * `muse serve` clients can send a skill part together with video parts in one `turn/start`; each video's `[Video #N]` label joins the skill's arguments in order, as image labels already do
  * When you ask for a checker or report that separates published from unpublished content, the agent is now prompted to rerun it and list items used only by unpublished content under their own draft-only heading, instead of calling them unused or leaving them out, before saying it is done
  * In the TypeScript and Python SDKs, a call that fails because the host process died now says how it ended (exit code or signal, and the end of its error output) in the error's cause; such a call can fail up to 2 seconds later while the SDK waits for that exit, and the cause does not mean the session can be resumed


  * **Security:** The `/goal` summary no longer lets goal text written by the model change the terminal title, clear the screen, or move the cursor; invisible terminal control characters are removed before the summary prints
  * Python and TypeScript SDKs: a command answered `overloaded` or `backpressured` with `retryable: false` is no longer resubmitted automatically; without the flag it still retries
  * After a resume that fails and reopens the session picker, the session you tried is selected as soon as the picker lists it, so pressing Enter right away no longer opens a different session
  * A prompt queued behind a running turn now reaches its UserPromptSubmit hooks with its text instead of an empty prompt
  * A turn on a model with a known context window now trims the output it asks for to the room the window has left, which prevents most request-too-large errors in long conversations
  * After a session log is deleted or replaced outside Muse, a subagent interrupt, stop, close or result read that the session protocol refuses now says why instead of saying the change can't be saved
  * The compatibility link in the SDK errors about the Muse Code host now opens the compatibility page instead of a missing page
  * A session that asks `muse serve` for workspace trust now opens with its extra workspace folders untrusted when `trust.json` cannot be read, instead of failing to open
  * Resuming a session that has to continue in a new session no longer fails when its newest checkpoint was written between turns; the conversation is kept
  * Session messages sent after a background task finishes can be approved normally. Pending approval cards show the background task trigger separately from the sender
  * Keep saved workflows available to resume after compacting and reopening a session
  * On a Mac where Muse Code cannot use the Keychain at startup, such as over SSH, the login screen now says why and how to fix it (run `security unlock-keychain` and restart Muse Code) instead of looking logged out with no explanation
  * Reopening a session with `--resume`, `--continue` or `/resume` no longer repeats an earlier subagent in expanded history when its saved subagent state could not be read
  * On Windows, a failed `muse sandbox windows setup`, or the setup a first start runs, now names the step that failed, such as a sign-in the machine's policy refuses for the sandbox account, instead of only reporting that its setup marker is missing
  * Older app versions can't resume a workflow that recorded a failed status check; update the app to resume it
  * When `settings.json` has no `schema_version` (for example, another tool created it), Muse now says to add `"schema_version": 1` instead of reporting a bare parse error
  * On a `muse serve` session, a command sent to a subagent while its history is still being rebuilt after a resume now answers that the subagent is busy and can be retried, even when the session cannot be saved, instead of reporting a save failure for a command that never ran
  * Reading a JPEG that is cut off before its end now fails with "the file may be damaged or invalid" instead of sending the broken image to the model, which rejected the request
  * On Linux, when two sandboxed shell commands start at the same time while `~/.config` does not exist yet, the second no longer fails with exit 125
  * On Linux, shell commands now run when Muse starts in a subdirectory of a Git worktree created with `git worktree add`, instead of every command failing with a "Not a directory" error
  * Workflow token budgets and child usage now count all of a child's work, not only its first turn
  * On Linux, the shared lock that keeps sandboxed commands from removing each other's protection of a missing denied path no longer lives in a file a temp cleaner can delete out from under a running command
  * On Linux, a sandboxed shell command no longer loses the protection of a missing path such as `~/.config` when another command sharing it finishes first after the sandbox's placeholder records were deleted, for example by a `/tmp` cleaner
  * A plugin skill you turned off stays off after the plugin's author moves its folder and you update the plugin
  * Stopping a task from the Tasks drawer or with `/stop all` no longer adds a second prompt row under your next message
  * On Linux, a sandboxed shell command no longer loses a deny inside a missing protected folder such as `.git` when another sandboxed command starts in the same workspace
  * Python and TypeScript SDKs: `submitFeedback` / `submit_feedback` no longer attaches a `commandId` to `feedback/submit` or resubmits it after a `backpressured` or `overloaded` answer; each call is one submit, as the wire defines it
  * Attaching an image no longer fails with "Access is denied" on Windows when the session folder does not allow hard links, for example inside a sandbox
  * `muse sessions` shows a parked side chat as a side chat of its conversation (`sideOf`) instead of an anonymous session beside it
  * `muse serve`'s hooks catalog read (`hook/list`) on a `settings.json` nobody could read now refuses with the read error and a recovery line instead of reporting zero hooks, and a resumed start (`muse resume <id>`, `muse exec --session-id <id>`) stops with the same refusal; a fresh `muse` or `muse exec` start keeps its permission-profile refusal, and commands that run no hooks keep continuing on defaults with the one warning
  * Reopening a session no longer fails when saving a turn's setup failed and the next turn reused the same rules or instructions
  * A forked session that ran before recording its workspace now takes the workspace on its next resume, so the resume picker lists it under the current workspace instead of hiding it as missing metadata


  * An idle session now returns the memory a compaction freed to the system about half a minute later, instead of often holding it for minutes


  * `session/read` of a subagent session now carries `modelTurnRunning`, which says whether the subagent is still running a model turn, when its parent session is open on the same server
  * `TurnErrorKind` gains `reasoningReplayRefused` (a chat that cannot continue after a model switch) and `contextOverflow` (a turn that cannot fit the model's context window), both not retryable, so session-protocol clients can tell these two failures apart; existing matches receive them in their catch-all arm
  * A session protocol `toolCall` item of a shell command now carries a short, display-safe title for the command (`bashTitle`) while Bash titles are on, so a client can label the row without parsing the model's raw text
  * `muse acp` is on by default, so editors that support the Agent Client Protocol (like Zed) can run Muse as their agent; the surface is experimental and may change in a later release
  * A `prompt.surfaces` setting turns developer-prompt blocks off by id (with an optional `default`) in global or project settings, and per session through session settings overrides; the five protected blocks stay on for now, and an unknown id is skipped with a startup notice (refused when a session sends it)
  * TypeScript SDK: `MuseClient.spawn` and `spawnMspConnection` accept a `spawnFn` option, so you can run the handshake and sessions against an in-memory fake host instead of a real `muse` process


  * Muse now records each session's developer instructions when it starts. When you reopen a session in the terminal (`--resume`, `--continue` or `tbh exec --session-id`) after changing `run.developer_prompt` in your settings, Muse saves the new text and uses it from the next turn. On a session whose developer instructions were set by this release's start or update, a remote send, open, list or poll made while a run is in its first step can wait until that step's checkpoint, never past the call's own deadline; other sessions see no change. Sessions created now cannot be opened by an older build that has this off
  * Muse checks its work more carefully: it tries other spellings and wider paths before saying something does not exist, finds which copy of the code a report is about before fixing it, reruns named failing tests in the setup they failed in, asks before a change a repository rule forbids or gates, reads the repository's own history and upstream branch, and stops to ask when a network policy blocks a step instead of routing around it
  * A workflow cancel that `muse serve` refuses now names the exact stop refusal in the error's new `stopRefusal` field, for example `stale_revision`
  * Muse keeps working when it built a result somewhere other than the screen, tab, page, or file you named, and adds it where you asked instead of offering to
  * Resuming a session after a crash now shows one notice listing the calls the crash cancelled, joined to the abnormal-exit notice when one prints, or on its own as a warning when it does not
  * Setting `developerPrompt` to a null or empty value in a session config now opts that session out of Muse's own developer context
  * Muse now states your session language pin on eligible main runs from the first visible output, deriving the pin deterministically from your own messages in the session (English when your input carries no language signal yet) instead of inferring a language from names, code, or tool output
  * A session on a host that `muse serve --per-session` or `muse attach --stdio` starts can turn its sandbox off or open its network at `session/start`, within what managed policy allows, when its client opts into the experimental API


  * On a `muse serve` session that has compacted, forking the conversation, including a subagent that starts from it, no longer fails as a malformed session log when a later turn's instructions are kept only by the compaction checkpoint
  * A `muse serve` session whose trusted workspace path is a symlink to a folder now starts with the project's custom agents instead of failing with "source root is a symlink"
  * In `muse serve`, taking back a queued message on a stuck session whose command queue is full now fails after 30 seconds with a busy error you can retry, instead of waiting until the session recovers
  * Long sessions that start many subagents no longer stop saving checkpoints: a subagent that finished and whose result the main agent already read, for example by waiting for it, now drops out of the saved session once the conversation no longer mentions it, even if nobody closed it
  * Messages that interrupt a subagent stop showing as queued when its replacement starts
  * Stop sends its interrupt again when the host says it is busy, so the running turn stops instead of running on
  * Reinstalling a plugin while a session is using it no longer fails when the only difference is the permissions of the plugin's top folder, which can differ when installs run under different umasks (for example one from a background service and one from a terminal); the copy in use is left alone and replaced at the next install after those sessions end
  * Body-completion receipts now reach session-protocol clients as dedicated history rows, so a timed-out, steered, or compacted-away tool body keeps its result and expansion state on the client instead of dropping them
  * The "session log flush degraded" note at the end of a turn no longer goes missing when a checkpoint flushed the session log after a save had failed earlier in the turn
  * A long session no longer stops with an error that its input plus the requested output exceeds the model's context window: when the window is nearly full, Muse asks the model for a shorter reply instead
  * A workflow cancel that hits a session storage error is now refused with a reason by `muse serve` instead of failing with an internal error
  * A message sent or queued while the agent is busy no longer shows "steer failed" and comes back to the input box when the agent is slow to confirm it; it stays queued and is delivered once
  * Sessions interrupted during startup now reopen normally instead of failing
  * Session index no longer rewrites itself forever and hangs shutdown when the sessions folder is under a path that is not valid UTF-8
  * Terminals that show program status (OSC 7501) now return to idle when a scheduled or other background turn completes after one of your turns failed, instead of showing that old error again after every background turn
  * Resuming the same Workflow preserves the user's token limit
  * Preserve background agent recovery after compacting and reopening a session
  * The "session log flush degraded" note at the end of a turn no longer goes missing when a save failed earlier in the turn and the turn then sent a video or settled a tool approval that waited across a restart
  * Show answers from `/goal resume` without reopening the conversation
  * Pausing a workflow no longer reports unfinished background work as a missing result
  * Message approval previews preserve comparison operators and underscores
  * Forking a resumed session that has a goal no longer fails when the session compacted in the middle of a turn
  * Compacting a session whose recent turns hold many full-size images, such as screenshots, now saves its checkpoint in most cases instead of skipping it, so the session can resume from that point; the compacted context keeps up to about eight recent full-size images as they are; older images, and a single batch of more than eight, are summarized


  * Resuming a long session uses less memory, because each tool-task record kept in memory is smaller
  * Reduce reply display delays after resuming sessions with long subagent histories
  * Resuming a session with many finished subagents uses less memory and does less work when it first reads each of them, because a finished subagent's tool history is no longer copied into the bookkeeping that tracks subagent attempts


  * `muse sessions --json` lists the sessions running on this machine, with who opened each one and whether it can be attached; `muse sessions --watch --json` keeps printing the list as sessions start and end
  * Several clients connected to the same session host can now drive one session together: each `session/resume` joins as a co-driver instead of refusing `sessionInUse`, submissions run one at a time in order (a busy submit queues unless it asks to steer or replace), and `driveHolder` names the earliest live driver
  * Send messages to running Muse sessions from the command line, including from the session itself
  * Session protocol serves `turn/modelAttemptStarted` each time a model attempt starts, before the provider is contacted, so apps can show the model as thinking only once it is working; in the TypeScript SDK, `ViewEvent` and `StaleDroppableMethod` gain `turn/modelAttemptStarted`, so code that matches them exhaustively needs a new case
  * `ItemKind` gains `subagentInput` — session-protocol clients get one item for each input a session sent to a subagent, when it was queued and when it was delivered, and a delivered subagent result names the row its Finished marker follows, so a client can show those rows in record order on resume
  * The agent now leaves a notice when it creates a goal or a cron job for you, and `/cron` lists and removes your scheduled jobs
  * The TypeScript and Python SDKs can now list a session's tasks, skills, and hooks, pause and resume workflows, request a recap, submit feedback, open a side chat, and search stored sessions without raw protocol calls
  * Session protocol reads of a forked session now report whether it came from a conversation rewind (`forkedFrom.isRewind`)
  * `muse attach --stdio <SESSION_ID> [-- <serve flags>]` connects a client's stdin and stdout to the host that holds a session, starting the session's own host with those serve flags when none does (except `--trust-workspace`, which a started host does not take), the same way locally and over ssh; it exits 4 when a TUI, `muse exec` or an older muse already holds the session
  * `muse serve --per-session` serves each connection from a fresh host of its own, which lists its sessions so another client can open and steer them with `muse attach --stdio <id>`; answers and notifications match plain `muse serve`, except that the host keeps running after your input ends (so no `session/closed` arrives) and its own diagnostics go to a log file instead of stderr; it does not take `--trust-workspace`
  * Settlement is refused only while a live driver holds the session: an attached observer's `turn/unqueue`, `approval/decide`, and `userInput/*` settlement refuse `sessionInUse` (naming how to join the drivers) while another live driver holds, and settle without taking drive once nobody drives, while observing prompts and replaying settled commands stay available
  * The TypeScript and Python SDK clients can send protocol commands the SDK does not wrap yet with `client.command`, which refuses the commands the SDK manages itself
  * `muse mcp list` and `muse mcp get` show configured MCP servers with their source, transport, and sign-in status
  * The TypeScript and Python SDKs can now run a turn in one call with `session.run`, which returns the final answer text, the turn's items, and its token usage, and stops the turn on an abort signal or task cancellation
  * `muse attach <session-ref>` opens this terminal attached to a session that is already running, as a second driver on the same timeline; unknown, ambiguous, not-running, and not-attachable references refuse with the reason and open no terminal
  * A client connected to `muse serve` over the session protocol can now list a session's subagents (running and finished) with ids, definition paths, parent, state, and result readiness, instead of parsing parent-stream child records
  * Sessions served by `muse serve` now remember the recovery mode a client picks when starting or resuming them, and reading a loaded session reports which mode is in effect and where it came from
  * Session protocol: a delivered subagent input item now carries `deliveredBeforeTurnEnd: true` when the subagent took that input before its parent's turn ended, so a client resuming the session can tell an interrupted turn from a finished one
  * `muse mcp add` and `muse mcp add-json` save MCP servers to user settings or the project file
  * `muse mcp remove` deletes MCP servers from user settings or the project file
  * When a command asks to run outside the sandbox, its approval prompt now offers "Always allow outside the sandbox in this workspace" for that command, so later runs of it there skip the prompt; an older Muse version can't resume a session that showed this choice until it updates
  * A session's peer-message history index is now a file inside the session folder, so a session folder copied to another machine resumes without rebuilding it
  * `muse serve` clients can run one model completion with no session, cancel it, and get its text, stop reason, model and token counts
  * A session protocol `subagent` item now names the subagent whose own session spawned it (`parentSubagentId`), so a client can file a nested subagent under its parent instead of under the root session


  * After a plan, the reply now says in plain words that nothing has changed yet and that you can reply `go` to start or say what to adjust
  * Clarified instructions for reading prior reports in Workflow children
  * Read long text lines in full when they fit the output limit, with byte-range guidance for larger lines
  * On `muse serve --listen`, only the client driving a session can change its approval mode or permission profile; other connected clients get `drive_required` and can take the drive with `session/resume` once the driving client disconnects
  * Workflows can read complete results from finished workers
  * The resume picker preview of a long, compacted chat shows its recent conversation, the same history you see after resuming
  * Compaction checkpoints keep answered questions and approval choices in a smaller form that holds no answer text; chats whose checkpoint holds one require a compatible app update, and older versions cannot open them
  * When Esc pauses a goal, the pause notice now stands out, the status bar and one reminder after your next message name `/goal resume`, and `/goal` lists the commands you can use
  * `/hud` can show the current session ID in the bottom status bar, the same ID `/status` reports
  * Paging back through a compacted chat over the session protocol now ends at one earlier-conversation item, as reading the chat does, and an older cursor before it answers that the view was truncated
  * `/feedback` uses the compressed upload that keeps sessions of up to about 760 MiB from the first launch, without waiting for Muse Code to fetch its remote settings
  * Incoming session messages now reach the client when the session protocol client is on: pending queue rows show the sender, effect label, and body, and delivered messages appear in the transcript, matching the classic client
  * In the `muse serve` session protocol, a finished workflow now lists its agents in the workflow's own order rather than the order they started, so every client numbers them the same way
  * Session protocol now streams the model's narration between tool calls as it is written, like final answers; saved chats do not change, so older versions still open them
  * The resume picker's comfortable view (`ctrl+o`) now explains why workspace status is unavailable — whether the workspace is not trusted, the probe sandbox is unavailable, or the status check failed — instead of silently omitting it; the default dense view is unchanged
  * Session protocol now marks a streaming message as narration or as the answer from its first word, so clients can show narration as narration while it is written; clients that ignore the mark see no change
  * The TypeScript and Python SDKs find `muse` on `PATH` when you do not pass a host path to `spawn`, and say what they searched when no host is found
  * Confirming a conversation rewind now shows "Preparing rewind…" right away, and the action rows stop showing a selection, so it is clear the rewind is underway before the server answers
  * When a waiting background notice keeps being refused its wake-up, the saved session now notes which hold refused it, so a stalled helper can be traced; an older Muse build cannot open a session holding this note, so update the app to open it (other sessions are unaffected)
  * Muse Code no longer updates a shared task (its status, plan, or fields) just because the task's own text or agent hints tell agents to; it does the work you asked for, then offers the update and waits for your yes
  * When you ask Muse Code to empty a directory or clean up files, its final answer now names what it removed and flags anything that looked unrelated to the task, such as another repository or a symlink into one
  * The TypeScript and Python SDK quickstart and cookbook recipes now teach the high-level client (`MuseClient.spawn`, `startSession`, `session.run`, `turn.cancel()`, `setModel`, `listModels`) instead of raw session protocol calls
  * A resumed chat whose saved view is damaged heals it from the log; a forked chat, which is not rebuilt, reports `projectionRebuildFailed` right away; health frames coalesce so the client sees the final state once
  * A loaded chat whose live view fails closed is re-loaded once from its log (weak registry hold, no reopen); a failed re-load announces `projectionRebuildFailed` once
  * After a `healthy` view-health signal, the client re-reads the view and adopts the turn state, skipping rows it already rendered
  * When the agent reads an image file, it now also sees the image's width and height in pixels, plus the original size when the image was scaled down, so positions it gives in pixels match the image
  * When you ask Muse Code to empty a directory or clean up files, it now lists what is there first, deletes what belongs to the task, and asks before deleting anything that looks unrelated, such as another repository, a symlink into one, or data; without your answer it keeps those items and says so
  * Bug fixes now get a focused failing test for each reported defect, and the regression test also covers the inputs the fix claims to handle beyond the reported one (another position or order, extreme or boundary values, and input rules the request restates), still without new test frameworks or extra full-suite runs
  * When you tell Muse Code about something the repository cannot show, such as a migration or a deployment that already happened, it now works from what you said, updates repository defaults that still point at the old setup, and remembers it in later turns instead of asking you to repeat it
  * Session discovery now lists up to 128 local and Claude Code sessions, up from 64; each machine still makes at most 64 of its live sessions discoverable until a later release raises that limit
  * Automatic Windows sandbox setup at startup now first explains the two local Windows accounts it creates or updates and what each one runs, then asks Yes or No; No exits without changing anything
  * When the only thing left is a background job the agent started, the turn now ends instead of the agent polling it; the job's completion or stuck-job notice wakes the agent to finish
  * When an answer compares many items on short numbers, such as estimates for several funds under several scenarios, Muse can now show them in one wider table that still fits a normal terminal instead of splitting them into narrow tables
  * The terminal UI now switches between light and dark themes when your terminal does, while a session is running, in terminals that report it (such as Ghostty, kitty and Contour), unless you set a fixed light or dark terminal background in `/theme`
  * Saved chats can now record that an approval is still being applied, so it settles exactly once after a restart; earlier versions can't open a chat that holds this record, and updating fixes it
  * When you ask whether something already built behaves correctly, the agent now checks each observation against the source the project follows, fixes only what is wrong, and keeps behavior that is correct, explaining why instead of removing it
  * When you ask for a 3D web page and the machine has no browser, Muse now installs a headless browser with the system package manager to check the page itself, and says plainly that the page was not run only if that install fails
  * When the agent reads a file with Windows (CRLF) line endings, it is told so, which makes it less likely to switch the line endings when it rewrites the file
  * On Windows, the agent is guided to write PowerShell commands such as `Select-String` and `$env:NAME = ...` instead of Unix commands such as `grep` and `export`, which PowerShell does not have
  * Muse Code keeps closely linked facts in one sentence, so fix and build summaries read as connected sentences instead of one fact per line
  * While a goal waits on something outside the session that ends at a known time, such as a soak or a cooldown, the agent schedules a one-time wake-up for just after that time instead of only snoozing
  * Saved chats can now record that the 3D generation service accepted a job, so its job ID is not lost if the call is stopped; earlier versions can't open a chat that holds this record, and updating fixes it
  * Resuming a session over the session protocol with a `modelId` now records that model the way `muse resume --model` does, and a model the host refuses keeps the session on its saved model instead of failing the resume
  * MCP servers and hooks now get your proxy settings (`HTTP_PROXY`, `HTTPS_PROXY`, `ALL_PROXY` and `NO_PROXY`), as other apps do
  * When more skills are installed than the skills catalog can list, built-in and prompt-named skills keep their full descriptions first and more of the other skills are left out to make room
  * A Muse build older than this release cannot open a chat in which a newer build resumed the session automatically after a crash and told the agent what was interrupted. Updating the app fixes it; other chats are unaffected
  * When you ask for a 3D web page in a sentence or two, Muse now checks it in one light pass (a desktop run, one input test, a fix and a final run) instead of its full review rounds, so short requests finish sooner; detailed briefs still get every check
  * Usage telemetry now trusts the certificate authority file set in `telemetry.ca_bundle`, so it keeps working on networks that re-sign TLS traffic with a company root certificate
  * Session-protocol clients: view cursors are now minted in the `v9:` spelling; a cursor in an older spelling is refused once with the standard "reopen without a cursor" guidance, and a view cache saved by an older build is rebuilt on first use, so no client silently skips or misreads events
  * When `muse serve` refuses a request to interrupt, stop, resume, reopen or close a subagent, the refusal now names the exact reason (for example `owner_not_running` or `attempt_history_unavailable`) instead of one general reason
  * A resumed session's snapshot now carries each Monitor's recent output lines, including the ones already delivered to the model, so a client shows the Monitor's tail right after resuming instead of an empty one
  * Muse follows your requests more closely: it answers a direct question first, keeps working when you send a question or remark mid-task, does not stop while a change you asked for is still unmade, asks its remaining questions before building on a partial answer, removes extras instead of hiding them when you ask it to simplify, asks you at once when a login only you can renew blocks the task, and no longer works around a download the environment blocks or a package index that fails its certificate check
  * Muse Spark 1.3 at `max` reasoning effort now gets the same full base instructions as every other model and effort, including the newer answer-style and grounding guidance
  * Through `muse serve` and the SDKs, stopping a subagent that has already stopped now answers `subagent_already_stopped` instead of `subagent_state_ineligible`, so a client can tell that race from a failed stop
  * Over the session protocol, a refusal caused by a session log deleted or replaced outside Muse now carries the error reason `session_log_lost` when resuming, sending or steering a message, compacting, renaming, forking, opening a side chat, leaving, controlling a subagent or workflow, or choosing an approval that saves something for later, so a client can recognize it without matching the message


  * **Security:** In `muse serve`, subagents and workflow agents now use the same approval mode as the session that started them, so an allow-all session no longer prompts for its subagents and a deny-unmatched session's workflow agents deny instead of asking
  * **Security:** Sessions in workspaces the user has not trusted no longer start any MCP servers. Startup withholds every configured server, shows one notice naming the withheld count and reason (project-scope servers are withheld unread, without being listed), and `/mcp` marks each knowable withheld server as "withheld: workspace untrusted". Trusting the workspace starts them on the next session
  * **Security:** Sandboxed Linux commands can no longer redirect their own approved network connections to a different local service than the one you approved
  * **Security:** A `!` shell command run in a session that `muse serve` hosts can no longer write the folders where Muse keeps its client credentials and settings
  * **Security:** In an untrusted workspace, the agent now asks for approval before writing to memory, showing what it wants to save, instead of running silently
  * **Security:** Sandboxed Linux commands can no longer redirect another concurrent command's approved network connections to a different local service than the one you approved
  * **Security:** A Meta API key after `Bearer` or `Authorization: token`, such as in a printed `curl -H` command or a provider error, is now hidden whole from the model, session logs and error output
  * **Security:** When a command running in the sandbox asks to reach a new host, Muse now asks for your approval before looking the hostname up, so a declined host is not looked up; only `localhost` names are still looked up first, to confirm they point at this computer, and a hostname that does not exist now also asks for approval before it fails
  * **Security:** A tool call's `shell` argument can now select only bash, zsh or sh (PowerShell or pwsh on Windows); any other value runs the default shell, so an approved command always runs under a shell you expect
  * **Security:** On Linux, sandboxed commands and file tools can no longer read sign-in details or settings in `~/.config/muse` and the other settings folders through a second mount of the same filesystem, such as WSL's `/mnt/wslg/distro` or a home folder bind-mounted at a second path; on such a computer a subagent started before updating can lose its work tools when it continues after `/resume`, and a command that walks that second mount reports the settings folders inside it as unreadable
  * **Security:** Muse no longer trusts its local session registry folder, or the startup folder of a session's own host, when it sits inside a folder another local user owns; that user could swap in folders of their own, and on a shared Mac change what is inside through folder settings
  * **Security:** A session's own host no longer starts through a folder link that another local user owns, even one reached through another link, since they could swap the link and move the host's files
  * **Security:** When your data folder's path is too long for its own socket, `muse attach --stdio` and `muse serve --per-session` now start their host under `/tmp/tbh-<uid>-rt` only when that folder is yours, mode 0700, and not a link (they create it when it is missing); otherwise they stop with an error that says how to fix it
  * **Security:** `/feedback` now removes more kinds of secrets, such as passwords in connection strings, authorization headers, JWTs and common API key formats, from your note, the recent activity, crash reports, the screen snapshot and the configuration snapshot before upload. Text that follows a secret-looking label, such as `token:` or `password:`, is hidden too, so a note titled "Auth token: refresh loop" is filed as "Auth token: [REDACTED]"
  * **Security:** A host that `muse attach --stdio` or `muse serve --per-session` starts now refuses a startup file that something changed after it was written, so another session cannot alter what the host starts with
  * When a subagent's result arrives on its own while the parent agent is doing other work, the parent is now told where to read the subagent's whole answer instead of only its first 512 characters
  * A recovered subagent's child view now shows its retained result after an explicit result read instead of an empty result slot
  * Model list no longer shows saved models the server does not serve
  * A chat whose compaction keeps failing to save its checkpoint no longer pays for a new summary on every request; after 2 failures in a row Muse stops automatic compaction for that chat, shows one error naming the cause, and tries again when you reopen the chat or a compaction works
  * A session parked waiting on watched external work now resumes when a watcher change event or a background task completion arrives, instead of staying on Working until interrupted
  * Moving another file onto `session-index.db` while Muse Code runs no longer shows the replaced file's sessions (unless another program has the new file open at that moment) or crashes the app
  * In the classic Windows console, such as a plain PowerShell window, the prompt and status symbols now show as readable characters instead of boxes with question marks
  * A turn keeps working after a long-running command it was polling completes
  * Retrying a queued turn that restart recovery abandoned now reports it as abandoned instead of looking still queued
  * Background work status results now tell the agent that completion arrives automatically, so it stops repeatedly checking status while a long command runs and waits for the delivered result instead
  * Late background updates keep stopped Monitors labeled as stopped
  * A fork reopened after it compacted no longer re-reads its whole history each turn, so damage in older history no longer stops it
  * A `muse serve` chat whose saved view fell behind its latest compaction now rebuilds that view from the compaction point when it is next opened, instead of re-reading the whole session log; earlier history shows collapsed behind the "earlier conversation restored from checkpoint" divider. If the records after the compaction point are damaged, the chat still opens and keeps working, starting from its newest message instead of refusing to resume
  * Opening a chat whose saved permission change was lost now shows the reset permission level when a resume would commit a reset, instead of the older, wider level. When the reset is refused or cannot be decided, it keeps showing the surviving level
  * Resuming a forked session no longer sometimes fails with a log-replay error that forced a recovery session instead
  * A monitor that stops itself for noise, timeout, or a closed stream now always records its stop reason in the session
  * When `/feedback` has to shorten a long session record twice to fit the upload, the notice after sending now shows the kept and dropped sizes of the record that was actually sent
  * Resumed forked sessions keep the grouped Ran commands card instead of expanded raw output
  * Moving a larger session index onto `session-index.db` while Muse Code runs no longer leaves the session list failing as a corrupt index
  * A chat whose newest compaction checkpoint belongs to a cancelled turn now refuses to resume, read, or fork with a clear error instead of reloading history from before the checkpoint; use `muse export` to recover its log
  * A compaction no longer leaves its checkpoint unwritten when the saved chat view is momentarily behind; the checkpoint is saved and the view catches up or is rebuilt from it the next time the chat is opened
  * A reminder whose duty names a tool that does not exist, or has a malformed tool token, is now turned off when the session starts, with a notice in the TUI and in `tbh exec` output that names the reminder and the token and says how to fix it, instead of failing silently each time it would run (under `tbh serve` it is turned off without a notice for now)
  * Two Muse Code processes that recreate a deleted session index at the same moment no longer lose one side's first writes
  * A session parked waiting on a Monitor watcher now resumes on that watcher's change lines even when the watcher was started by the canonical Monitor path, instead of staying parked until interrupted
  * Reopening a compacted conversation no longer runs completed queued messages again
  * A session that paused to wait now resumes when its background task finishes instead of staying stuck until you intervene
  * Running /compact in a long session with a saved context checkpoint no longer freezes the terminal for tens of seconds and then fails with "no compactable run is available"
  * Replies that switch into another script (such as Chinese characters) mid-task are now retried once so progress text stays in your language
  * A fork or side chat of a fork that has compacted starts from that fork's newest checkpoint instead of re-reading its whole history
  * Parallel tool calls start their hooks without waiting for each other
  * A resumed command with an unrecognized result status no longer shows as succeeded
  * Agent acts on a finished background task instead of waiting for the next message
  * Cancelling or steering a run waiting on a covered external wait now takes the cancel or supersede exit instead of reporting an error or resuming
  * `session/read` on a subagent's session no longer keeps showing its worktree as `active`, or a delivered input as queued, when the parent recorded the change during an earlier read
  * A tool call that finished just before a crash no longer keeps its settled row after resume; the resumed view marks it `— unresolved` so an uncertain outcome is never shown as settled
  * Subagent guidance now tells the parent agent to fetch a truncated child answer itself instead of spawning a reader, to poll long waits without a fresh watcher subagent per round, and to stay silent instead of posting a status update every time a subagent returns with nothing new to report
  * Typing into a prompt you recalled with Up no longer throws away the message you were writing; the recalled prompt shows `· edited` next to its history position, and Down or Esc brings your unsent message back
  * Over the session protocol, a reread or resumed compacted chat no longer keeps showing restored earlier messages from a turn that was taken back
  * File edits in Windows-style (CRLF) files now match multi-line text written with plain line breaks and keep the file's CRLF line endings in the replacement; a failed edit says when only the line endings differ
  * A forked chat that opened in the terminal but failed to load elsewhere now opens in all clients
  * Background work waits no longer loop on repeated status checks that burn turns
  * Answers and other tool results that mention bearer tokens in plain words, such as "JWT bearer tokens", now reach the model unchanged instead of showing a redaction marker the model could copy into code; real bearer credentials are still hidden
  * A resume whose load quarantines a corrupt cron database now reports it on `session/resume`, so the client shows the warning row once
  * A parked run resumes when the watcher task it waits on finishes
  * When the same plain model failure stops two turns back to back with nothing shown between them, it now appears once while the session runs, as it already does after a resume
  * Built-in skills you start with a slash command now name tools the way the model is offered them, so it calls them by the right name (not yet with `--no-session-log`)
  * Built-in skills that a custom agent preloads now name tools the way that agent's model is offered them, so it calls them by the right name
  * The SDKs no longer list a question from a turn that already finished as still waiting for an answer after a resume
  * Default Light theme: darker secondary, success, warning, accent and stroke colors for readable contrast on white
  * Forking a session, or opening a side chat from it, no longer fails with "invalid_target" when the session compacted and later saved a checkpoint while catching up
  * Research workflows use complete large results through verification and report synthesis
  * Sessions started on standalone `muse serve` with a plain `session/start` now get an automatic name, served on `session/read` at start and after the first turn, like the TUI's embedded host
  * A Workflow whose script already finished no longer fails because one read of its records failed briefly while its final summary was being built; it retries for a short while, and a read that keeps failing fails the Workflow with a reason saying its records could not be read
  * A finished background task no longer starts a second agent turn beside one that is still working, which refused compaction checkpoints
  * The quota pace offer ("You're using your quota fast") now appears in sessions on the new TUI client just as in classic sessions, instead of never showing
  * A chat no longer compacts early just because a background detail such as its session name was filled in after the first reply; the context-size estimate now counts only what actually changed
  * Background-task results and monitor events queued while the chat sits idle are delivered without waiting for your next keypress; a parked end-of-turn wait no longer strands them for hours
  * A session whose saved history no longer matched its live record of a turn now keeps saving compaction checkpoints instead of failing every attempt until a restart, so it still resumes from its latest compaction
  * An image wider or taller than 2048 pixels, up to 6144, sent over the session protocol, such as a full-screen screenshot, is now resized to fit 2048 pixels before the model sees it, as in the terminal app, so apps can show its thumbnail in the sent prompt and rewind and resume keep the image
  * A rotated phone photo that is resized or re-encoded before the model sees it, because it is over 2048 pixels or 2 MiB, now stays upright instead of turning sideways
  * On a store kept on an NFSv3 mount, a chat's history in `muse serve` stays readable after a restart instead of being reported unavailable
  * Workflow reports retain earlier results after a subagent follow-up
  * Running `/compact` keeps its progress indicator visible while the summary is being prepared
  * Resuming a compacted session whose last turn was taken back now shows the conversation since the last compaction, as the other clients do, instead of replaying the whole log or showing the taken-back turn's summary
  * When a finished background task wakes the agent, the waiting turn now ends first, so it cannot resume beside the new turn and block its checkpoints
  * After a crash and resume, orphaned background monitor calls now revise to "Review … unresolved" like other orphaned tools instead of keeping their pre-crash settled text, and the revised row keeps its duration stamp
  * Long sessions that run Workflows nonstop keep saving their resume checkpoints. A checkpoint no longer keeps every finished child of a Workflow that has ended, which grew it until saving failed after about 2,000 children. Asking a child of a long-finished Workflow for more work now explains that the Workflow has ended. Opening a session compacted this way needs this app version or later
  * `/goal resume` now starts the resumed turn when it is sent while a turn or a `!shell` is running, or at the moment the goal reminder pauses the goal; before, the goal could show as active while nothing ran
  * Long tasks no longer stop early after announcing the next step; shell commands that already finished no longer block the agent from continuing
  * `view/subscribe` from earlier history of a session whose latest compaction belonged to a turn that was taken back now refuses with the same error as reading the session, instead of pointing the client at a cursor that gives the same answer again
  * After you store a different API key or sign in to another account, a restarted `muse serve` lists that credential's models instead of the previous credential's saved model list
  * Side chats opened by session-protocol clients keep the workspace, model and MCP tools of the session they branch from
  * Apps connected to Muse Code no longer show a hook that blocked a prompt as a rejection when that block never took effect
  * After starting a long command in the background, the agent ends its turn and reports the result when it finishes, instead of sometimes waiting up to five minutes and missing the finish
  * Resuming an older session from a connected client no longer drops an earlier completed turn from the model's context, or names it as unreadable, when a leftover restart followed it
  * When the model catalog service answers with no models, the app now reports the catalog fetch as failed instead of silently emptying the model list
  * `/rewind` no longer offers points from before a compacted summary in older sessions whose summary cannot start a branch; the points after it are shown as unavailable instead
  * On macOS and Linux, a damaged saved-session index is now set aside and rebuilt automatically, so `/resume` no longer stays slow until the file is removed by hand
  * The terminal now redraws the chat area when its window regains focus, so a garbled frame recovers instead of staying broken
  * A forked session keeps its folder, model and provider in the session list after its first turn, instead of being listed with none
  * Commentary and tool text that flips into French, Spanish, or Indonesian during an English session is now resampled like foreign-script flips
  * Reading a very large session through `muse serve` now returns its details with pageable history instead of failing with "response exceeds the outbound frame limit"
  * Preserve session recovery state when saving the next checkpoint
  * Resuming or forking a session whose last turn was taken back after it saved a checkpoint without compacting now continues from the previous compaction, instead of refusing the session or replaying the whole log
  * Standalone `muse serve` generates session titles when automatic naming is on
  * Reopening a session no longer makes the agent start a turn by itself to react to a background command that quitting had stopped. The reopened transcript then shows the command as backgrounded, with no finished row
  * Paging back through a session that was compacted under an older version now stops at the earlier-conversation summary once the session has been read, as reading it does, instead of showing the history from before the compaction; after a new turn, that history can still appear until the session is read again
  * A file link whose label is its own absolute path now shows that absolute path in the TUI transcript instead of shortening it to a workspace-relative path, so asking for a file's full path gets the full path
  * A session no longer becomes unreadable ("MalformedJsonl") after it compacts its context while a turn and a background task's follow-up are running at the same time
  * Resuming a chat from a saved position after `view/unsubscribe` no longer sends an event twice when a change lands while the resume is reading history
  * A session started with `/goal` is no longer named after Muse's hidden goal instructions in `/resume` and in apps that list your sessions; it shows your first prompt, or no title until you send one
  * After resuming a long session, a new agent can no longer reuse the name of a child from a long-finished Workflow under the same parent. Before, the resumed session allowed the name while the full session history refused it. Opening a session that holds such a name needs this app version or later
  * A session waiting at the end of a turn now wakes when a result arrives that would wake an idle session, such as a failed background command or a message another session sent to wake it, including one that arrived just before it began waiting for background work, instead of staying on Working until you type
  * A session reopened after the previous process stopped in the middle of a batch of tool calls now keeps saving compaction checkpoints instead of failing every attempt, so it still resumes from its latest compaction
  * Built-in skills you start with a slash command in the terminal app now name tools the way the model is offered them in every session, including ones started with `--no-session-log`
  * A checkpoint records its foreign-prefix length, so resume of a log with foreign lines below the checkpoint no longer refuses on the ordinal check
  * Stopping a subagent after another message now ends its running work instead of only marking it cancelled
  * An active `/goal` keeps working on its own after a reply that did not continue it, instead of waiting for you to send another message
  * Resuming a session saved by an older version whose last turn was taken back after it wrote a checkpoint without compacting now continues from the previous compaction instead of refusing the session
  * In `muse serve`, a resumed or forked chat whose saved reasoning effort is `ultra` now runs at `xhigh` while `ultra` is unavailable, as a newly chosen `ultra` already does; the saved choice is kept and applies again once `ultra` is available, unless you set the effort again in the meantime
  * When Muse dies on a memory fault (for example a disk that fills up mid-session), your terminal is put back to normal instead of being left without echo until you run `reset`
  * After a chat reopens from a crash, queued follow-ups and background results now wait for your next message instead of starting a reply on their own
  * Resumed sessions keep the Workflow tool again, including sessions saved by an older version; when a session's saved Workflow version can't be used, it uses the version a new session gets instead of asking you to start a new session
  * A browser game built on a remote machine now hands off an SSH tunnel command with its local URL, so you can open it from your own computer
  * Several `muse serve` processes sharing one data folder no longer grow the session index write-ahead log by about one index size every few seconds, which could fill the disk
  * In long turns, skill, memory and to-do suggestions now still see your latest request, so a suggestion no longer contradicts it, such as adding tests when you only asked for an explanation
  * A session an app or SDK starts with a chosen model keeps that model in session lists and after the host restarts, instead of switching to the host's default model
  * Settings, credential, and trust files larger than 16 MiB are now refused with an error instead of being read into memory whole
  * When one agent in a Workflow cannot confirm that its start was saved (for example, because the disk is full), the Workflow's other agents now keep running instead of being stopped
  * `/goal resume` in the terminal now puts the goal back to paused when the resumed turn then fails to start for good, so another `/goal resume` can start it; before, the goal could show as active while nothing ran
  * When a finished background task wakes the agent after a resumed goal turn, its result now waits for the next turn instead of running beside it, which refused compaction checkpoints
  * A session waiting at the end of a turn no longer stops waiting early because of a message from another session that it already read during that turn
  * Keep Monitor stop status tied to its source session after a rewind
  * Paging back through a compacted `muse serve` chat now stops at the earlier-conversation summary from the first page when its view was rebuilt, and for a chat compacted under an older version it keeps stopping there after a new turn once the session has been read
  * File paths with apostrophes display correctly in `/rules`
  * When you tell the agent to stay inside one folder, it keeps its throwaway test scripts there instead of writing them under `/tmp`
  * A session you fork or start through `muse attach --stdio` beside the one it opened is now listed by `muse sessions` and reopens on the same host with `muse attach --stdio <id>` while that host runs
  * A background compaction summary that finishes while an internal turn is already running now installs after that turn ends, instead of mid-turn where its checkpoint was refused
  * Pending message batches keep sent messages marked as sent when delivery remains unconfirmed
  * `session-message send` reports success after a Linux session accepts the message
  * Sending a session message no longer stalls while another session updates the session list
  * On Linux, messages sent from inside a session now show as accepted instead of unverified
  * Several `muse serve` processes sharing one data folder no longer rewrite the session-name list in the session index on every maintenance pass, so session list subscribers stop getting a change notification every few seconds
  * Sending or resuming a session no longer fails with "projection failed: tool-result clear entry did not match" when a stored clear record matches no result or matches more than one; the bad entry is skipped and the session continues with the old output left in context
  * The `/resume` preview of a session a `/goal` drove no longer shows Muse's hidden goal prompts as your messages
  * Resuming a session with a side chat no longer fails
  * Worktree sessions load project skills, rules and hooks from the worktree copy, so edits there take effect and skill files stay readable
  * Opening an older, never-compacted session from a connected client for the first time no longer reports a stale `runtime_turn_task_lost` failure from a leftover restart as its last turn
  * `muse serve` now frees a session's memory when the session is left or unloaded, so a long-running server no longer grows with every session it has served
  * Scheduled and background wakes queued while the agent is idle no longer wait for your next message after a lost wake-up signal — the runtime re-queues the wake itself once the blocking state clears
  * A `muse serve` chat that was compacted and has an unusable saved view (unreadable, or left as a terminal marker) now builds that view from its latest compaction point when it is next opened, instead of re-reading the whole session log; earlier history shows collapsed behind the "earlier conversation restored from checkpoint" divider, and records missing or damaged before the compaction point no longer stop the chat from opening
  * Resuming after successful context compaction no longer shows a false interruption warning
  * Show MCP tool and server names while a call is running
  * Resuming a chat with a lost record above a checkpoint reopens with permissions reset to defaults and a warning instead of refusing
  * When you dismiss or interrupt a question prompt, the agent now treats the unanswered questions as still open and asks about them again before building on them
  * Recovering (`muse workflows recover --apply`) or resuming a workflow interrupted on Muse Code 1.4.5 or earlier keeps its finished agent calls, reruns the ones that were still running from the start, and says which model each rerun used
  * Agent cards show the total number of tool calls
  * Answering a pending question right after a crash resume works again: a submit that meets a full queue waits for the next drain instead of dropping
  * A resumed subagent's turn now waits until a background task wake or a compaction install in its session finishes, instead of running beside it where compaction checkpoints were refused
  * `muse serve` no longer sends `"cost": null` in a session snapshot's token usage before the first model reply, which made schema-checking clients reject the snapshot; an unpriced cost is now left out, as the protocol schema defines
  * Fixed subagents failing when receiving a message after the parent conversation was compacted
  * The TUI no longer occasionally runs one needless extra auto-compaction right after a compaction that happened during a reply, in a reopened session, or after a background task's reply
  * On a Mac, when you ask for a link to a page Muse built, Muse now gives the file path or the start command right away instead of asking what to do, and says plainly when a server it started stops as Muse quits
  * `session/resume` of a side chat now reports the chat it came from in `sideFrom`, as `session/sideChat` already does, and no longer reports it in `forkedFrom`; `session/list` now reports `sideFrom: null` for a just-opened side chat too, as it already does for every other session
  * Subagent retries return the saved creation result when execution recovery is unavailable
  * Fixed a task-history error that could prevent interrupted Workflows from resuming after a restart
  * When the verify observer reviews a finished turn, it can now see the end of a long tool result, where a check usually prints whether it passed, as well as the result's start — so a task that already passed its check is less likely to be sent to verify again
  * Paging back through a `muse serve` chat compacted under an older version now stops at the earlier-conversation summary from the first page after a resume, even when a new turn lands before that page
  * A session resumed thousands of times, for example by repeated `exec` runs, no longer saves every resume's start records in each checkpoint, which had made its checkpoints too large to save
  * Resumed workflow reports retain results completed before the pause
  * When Muse fails to start because of a setting, the error a session shows now also says to fix the setting and start Muse again
  * Prevent interrupted subagents from failing or repeatedly waking when background commands finish
  * Keep compaction progress visible in reopened sessions
  * `muse mcp get` and `muse mcp list` text failures now print the pending MCP warnings ahead of the error line, matching the `--json` stderr behavior
  * In `muse serve`, a text message that starts or steers a turn on a stuck session that cannot take more commands now fails after 30 seconds with a busy error you can retry, instead of never answering
  * In the TypeScript and Python SDKs, `turn.unqueue()` now always hands back the queued draft it reclaimed, whatever order the server's replies arrive in
  * A long session no longer saves every past prompt's intake records in each checkpoint, only those whose message the saved conversation still holds, so checkpoints of sessions with thousands of turns stay small enough to save
  * `muse mcp list` and `muse mcp get` fault reports now name the exact project file at fault and classify non-file settings paths correctly
  * `muse mcp list` and `muse mcp get` report an error when repository markers cannot be read instead of silently omitting project servers
  * In a short terminal, the rewind confirmation keeps its warnings and the selected action on screen, Enter no longer confirms an action the screen could not show, and a terminal too short for any action asks you to make it taller
  * When a running session's log file or folder is deleted or replaced outside Muse while Muse is saving to it, Muse no longer starts a new log partway through or writes into the replacement. It says the log was deleted or replaced, stops saving that session and refuses new messages and setting changes there; run Muse again to start a new session. A lost log of another conversation, such as a side chat's, stops saving only that conversation. If the log file itself was moved away instead, Muse says so and saving resumes once you move it back
  * After the session log is deleted or replaced outside Muse, answering an approval with allow once, allow for this session or reject still reaches the waiting tool and the turn finishes; once Muse has noticed the loss, a choice that would save a rule for later is refused and says why
  * After a session log is deleted or replaced outside Muse, renaming the session, changing permissions or a setting, sending a message, `/compact`, `/new`, `/clear`, rewinding, and messaging, following up with, resuming or reopening a subagent from its view say so and what to do instead of a generic or misleading error, from the first thing you do after the deletion; a `/goal` change the running turn already received is no longer shown as still waiting to reach the model; leaving the session over the session protocol says so when its log was replaced; and `muse exec` no longer adds a second error at exit or says it flushed the logs when a signal stops it
  * When a session log is moved or deleted outside Muse, turn and leave errors over the session protocol and the `muse serve` stop line say so and how to get saving back, `/export trajectory` says the log is missing and to move it back instead of suggesting `--no-session-log`, and `/new` or `/clear` held back by another conversation's moved log names it
  * After a session log is deleted or replaced outside Muse, `/fork` and `/side` say so and start nothing, even when one is the first thing you do after the deletion; `/resume` into another conversation, such as a side chat, whose log was lost while Muse was saving it alongside this one is refused before it can stop the current conversation's running turn or background work; and when you leave a session whose log was lost, its notice says so and no longer offers to resume it, whether that session did not shut down cleanly or Muse stopped waiting for it to shut down, and the "To continue this session" line that `/clear` and `/new` show for it is removed when that notice appears
  * When a session log is replaced outside Muse, or deleted on macOS or Linux, while a save to it is still unconfirmed, Muse now says the log was lost instead of reporting a failed flush every time, and another conversation's lost log, such as a side chat's, no longer holds back new messages, `/fork`, `/side` or new subagents in the conversation you are in
  * While a confirmed conversation rewind is preparing, the exit key (Ctrl-D, or your remapped exit binding) works again: the first press shows the "press again to quit" hint on the rewind screen, and when work is still running the exit confirmation appears and Stay or Esc returns to the rewind
  * When you ask for a plan in a file, the agent now saves it at the path you named (or a visible spot in your project) and replies with the link, a one-line verdict, and the key decisions instead of pasting the whole plan into chat
  * On a Mac, after Muse hands you a file path or a start command for a page, Muse no longer goes back to start a hidden background server for it
  * A host started by `muse attach --stdio` or `muse serve --per-session` no longer stops taking connections or ignores `SIGTERM` for as long as one of its sessions is slow to respond
  * A model whose catalogue entry gives its context window but no output limit now shows in the model list, keeps that window for compaction, and uses the standard output limit
  * Paging back through a `muse serve` chat compacted under an older version now stops at the earlier-conversation summary even when the session was never resumed or read since the server started, instead of showing the history from before the compaction
  * On a short terminal during a running turn, the plan panel now folds to fewer rows instead of pushing the live status row (token use, when the HUD tokens field is on) out of view, so the current plan and token use stay visible together
  * Prevent empty background notifications from adding turns or blocking rewind
  * Terminals that show program status (OSC 7501) now see Muse as working while a turn started by a finished background task, a schedule, or another wake runs, instead of keeping the previous turn's done or idle state
  * In `muse serve`, a message that runs a skill on a stuck session, or a cancel sent to a stuck session that cannot take more commands, now fails after 30 seconds with a busy error you can retry, instead of an internal error (skill) or no answer (cancel)
  * A session reopened after the previous run was stopped while still saving now keeps saving compaction checkpoints instead of failing every one until the next restart
  * After a resume, answering a pending structured prompt no longer silently drops your Enter when a stray key lands before the retry sends; the staged answer still sends exactly once
  * Keep the compaction status visible after resuming a session
  * Paging back through a `muse serve` chat saved by an older version now also stops at the earlier-conversation summary when that chat was condensed by a periodic history checkpoint, or by a compaction whose checkpoint was skipped, instead of showing the history from before the checkpoint
  * Messages from hooks no longer appear as rows in the transcript; they show only as a brief status notice
  * A resumed session whose scheduled job fires as its first turn starts now saves that turn's compaction checkpoints instead of skipping them
  * When the agent checks on a command that is still running and the new output is longer than it asked to see, it now gets the newest output as well as the start, with a line counting the bytes left out between them, instead of only the oldest part
  * On a Mac, when you ask Muse to keep a server running, Muse now says it cannot keep it running after it quits and gives the command to start it, instead of promising to look after it
  * With many sessions running in their own processes, new TUI sessions and `muse exec` runs keep local session messaging: once only 16 of the 64 local session slots are free, sessions a program opens through `muse serve --per-session` (or as a further session over one `muse attach --stdio` connection) stop being listed in `muse sessions` instead of taking those slots, while each Desktop tab's own session, and the forks and side chats made on it, still register until all 64 are taken
  * A background task or workflow that finishes during a turn that compacts its context no longer makes every later turn fail with "event id … conflicts with an existing event"
  * Terminals that show program status (OSC 7501) now see Muse as working while it compacts context, starts a turn, or generates a recap you asked for, instead of the previous turn's done or idle state
  * Scheduled prompts with an hourly or faster cadence now fire during both passes of the repeated hour when daylight saving time ends, instead of skipping the second pass
  * Keep the compaction status visible after returning from a side chat
  * A session saved by one Muse Code build can take new prompts when a differently compiled build reopens it, instead of failing to send with an internal error
  * While a long command runs in the background, Muse no longer keeps re-checking its log file or process from new shell calls; it ends the turn for the automatic result or watches progress with the `Monitor` tool
  * Checkpoint-carried fork seeds the loader must accept are no longer refused as mismatched: covered turns and carrier children count the way the replay mints them
  * A host started by `muse attach --stdio` or `muse serve --per-session` whose last client left after a session stop timed out now exits once that stop finishes, instead of staying up until the session is unloaded for being idle
  * Assistant replies stay visible in short terminal windows
  * The Python SDK now derives its schema fingerprint from its wheel's bundled schema when imported from inside a source checkout, instead of the checkout's live schema
  * A session whose reminder list was lost across a restart now reopens instead of refusing every turn
  * Resumed subagents report a missing answer instead of empty success after exhausting their reminders
  * When the server refuses a login because the Muse Code app is deactivated, the login panel now shows that reason and that signing in again will not fix it, instead of saying the API key is invalid
  * Subagents are reminded to submit required results before reaching their step limit
  * A subagent's view keeps its activity in order across parent turns, and a cancelled or failed attempt's result row no longer reads Result ready
  * A long session no longer saves the approval history of every past tool call in each checkpoint, only approvals still pending, approvals that grant a session-wide permission, and those whose tool call the saved conversation still holds, so checkpoints of approval-heavy sessions stay small enough to save
  * A session whose workspace folder was deleted mid-session now recovers on the next tool call instead of failing every tool
  * Resuming a compacted session restores subagents that finished before the checkpoint instead of dropping their rows
  * Compaction now works up to the model's real context window instead of stopping at 512,000 tokens, and when Muse cannot tell which recent messages a turn must keep and so skips compaction, a turn larger than the context window now fails right away with a clear "could not fit within the model's context window" error instead of being sent for the provider to refuse
  * When a chat's own messages already fill the space compaction must keep, Muse no longer pays for a summary it would throw away on every request, and the compaction error names the kept messages as the cause
  * Resumed sessions can continue after an unrecorded tool result, with the outcome shown as unknown
  * Workflow retries that had started but were interrupted before their first model request now continue after a restart instead of being held back
  * When a conversation rewind is refused before it starts (the command queue is full or closed, the request fails, or the server rejects it), the rewind screen now shows why instead of returning to its choices with no message
  * A clean successor fork of a compacted session (its summary flattened ahead of the model's answer) is no longer counted as a mismatched seed: the answered summary is its context run, not a turn
  * When `muse attach --stdio` gives up on a session host that is slow to start, the start log its error names is kept instead of deleted
  * After resuming a session, a question the agent asked can no longer be answered twice, so the agent gets exactly one answer
  * After a crash, reopening a chat in the terminal no longer starts a reply on its own — queued follow-ups and restored results wait for your next message instead
  * In `muse serve`, a background compaction started at the soft context threshold is now applied instead of being thrown away, so served sessions usually compact in the background instead of waiting on a blocking compaction at the hard threshold
  * Background task results, scheduled check-ins and watcher events no longer stop waking an idle session after a workflow worker finishes
  * Reopening a chat no longer drops completed workflow turns after compaction
  * Resuming a session after an interrupted compaction no longer fails when the leftover compaction records are large
  * After you pause a workflow, later context compactions keep working instead of failing every time; if a paused workflow can't be kept in the saved context, Muse tells you it can still be resumed in this session but not after a restart
  * While `/goal` works on its own, a progress reminder now comes after about 30 model calls without reported progress, as designed, instead of about 15, because each call is counted once
  * Scrolling back through earlier output with the mouse wheel or trackpad works again while a session runs; clicking in the input no longer moves the cursor
  * When one Workflow worker's results can't be claimed, background updates for every other session, its parent included, still wake an idle session; only that worker's update waits
  * With a goal reminder active, when the only thing left is the result of a watcher the agent started on a long job, the turn now ends instead of the agent polling; the watcher's notice wakes the agent to finish
  * On a Mac with a locked Keychain, such as over a remote login, signing in now says to run `security unlock-keychain` and restart Muse Code, with the Keychain's own error code, instead of showing only an internal code
  * The desktop app now shows the saved history of a conversation that Muse Code 1.4.9 to 1.4.14 still has open in a terminal, instead of an empty history
  * In `muse serve`, a background compaction whose summary finishes while the next turn is running is now applied when that turn ends, instead of being discarded when that turn starts its own compaction
  * A host that `muse attach --stdio <id>` starts now lists that session from its first `session/list`, with the session that opened it (`spawnedBy`), even when the session's previous host exited before indexing it
  * Terminals that show program status (OSC 7501) now see Muse as waiting for you when a turn ends by asking a question in plain text, instead of done
  * Sandboxed commands and hooks no longer fail at random with "Can't find source path" while another sandboxed process in the same workspace exits
  * In a terminal pane only 5 or 6 rows tall, the end of a turn no longer leaves a blank-looking session: the last line of the conversation stays visible above the typing area, so a session with history no longer looks like a fresh start
  * Keep Goal recovery usable when compaction leaves a paused workflow behind
  * Over the session protocol, resuming a session the host still has loaded after its log was deleted or replaced outside Muse now refuses with a message that says so and how to go on, instead of answering that the session was not found or resuming it as if its log were intact
  * When /feedback or /bug cannot upload because there is no Model API key, the message now says how to get the report sent: set a Model API key so /feedback can send it
  * Workflow workers no longer get a background-command reminder queued while their turn is still running, which could stop them from submitting their result
  * A hosted session no longer skips a compaction checkpoint after a subagent's write to the same session file recovers from a disk error
  * Code blocks inside quotes keep their indentation and highlighting, and their fence lines no longer show
  * Through `muse serve` and the SDKs, stopping a subagent that another subagent started now stops it instead of failing
  * Avoid a false active work warning when quitting a resumed fork
  * A periodic context save that fails, for example on a storage error, no longer ends the turn; the save is skipped with a note of why and the turn goes on, and a save whose cleanup of older history fails still counts as saved
  * After a crash, a `!` command that had not finished is marked cancelled with a note that it may have run, instead of an empty result
  * When queued background work cannot be started, the failure is now written to the local diagnostics that `/feedback` sends, and to the terminal outside the full-screen view, instead of being silently dropped
  * A chat keeps the name saved in its own history when you open it, even if Muse's separate list of names has lost it; before, it could get a new automatic name and `muse resume <name>` stopped finding it
  * Truncated shell output keeps its correct total size when output arrives slowly
  * Over the session protocol, resuming a session that a client had left with `session/leave` no longer reports that its last run ended abnormally
  * Sandboxed hooks and commands no longer fail at random with "Can't find source path" when another sandboxed process in the same session starts or exits
  * Stopping a paused workflow now still reports the stop after Muse restarts
  * On macOS, pasting a screenshot with Cmd+V now attaches it in terminals that send an empty paste for images, such as VS Code and Cursor
  * Right after an upgrade, `muse attach <session-name>` now waits for the session index to finish reading session names (it prints "indexing session names after an upgrade..." while it waits, as `muse resume <name>` does) instead of refusing that the session-name authority is unavailable; before, every retry refused the same way
  * Reading a forked or rewound conversation over the session protocol now shows the messages you sent in its copied turns that were missing before: each message of a turn that began with several, a message with an image, and a message you sent while the original turn was still working
  * Terminals that show program status (OSC 7501) now see Muse as waiting for you when a quick turn ends on a plain-text question before Muse confirms your message, instead of done
  * A long `muse exec` session that resumes for every prompt no longer stops saving its checkpoints after a few thousand prompts, because every session now drops the records of prompts that the conversation summary has already replaced
  * Clarify guidance to decode Workflow report fields before quoting them verbatim, keep literal escapes, and place commentary outside the quote
  * During the five seconds that a hook's block, failure or timeout notice shows in the lower-right corner, another hook's message no longer replaces it and is not shown
  * After Muse Code restarts from a crash, messages you queued before the crash now run before your next message, once each and in the order you sent them; before, your new message ran first
  * With a goal reminder active, a background command the agent stopped itself (or saw finish while checking on it) no longer counts as still running, so the reminder can send the agent back to unfinished work instead of leaving the session idle with nothing left to wake it
  * Apps connected to `muse serve --listen` now get the `session/started` notification before the reply to `session/start`, the same order as over stdio
  * A subagent whose definition declares memory no longer stops with a memory error partway through its work, and it now saves its context when its history is compacted, so reopening it stays fast
  * A paused workflow now stays resumable after Muse restarts even when a context compaction happens before any session checkpoint
  * When Muse asks a clarifying question, the recommended option now keeps the full scope you asked for instead of offering a reduced or skeleton variant, and on a request that already settles the outcome it proceeds without stopping to ask
  * Restore missing Workflow failure notifications when a child start cannot be confirmed
  * Rewind works in forked conversations, including copied messages and new messages added after the fork
  * After a crash during automatic naming, a chat whose history already holds its name keeps that name on the next start instead of getting a new automatic one
  * In `muse serve`, when a busy session has not started a message within 30 seconds, the message is now withdrawn with a busy error you can retry, instead of an internal error after which it could still run later
  * `muse exec` with a model already chosen no longer exits when the model catalog service answers with no models; it prints one notice and runs that model
  * A `muse exec` session that resumes for every prompt no longer adds a record per prompt to every saved checkpoint, which made such sessions stop saving checkpoints after a few thousand prompts
  * `/stop all` in a subagent's thread now stops that subagent's own running subagents instead of reporting the stop as failed
  * A `muse serve` chat that an older Muse version still holds open now shows its saved history when its log had an unreadable stretch, instead of showing no history
  * When you resume a session and its log is deleted or replaced outside Muse before Muse saves anything new to it, Muse now tells you what happened to it instead of quietly starting a new log or writing into the replacement. A session log or folder moved away outside Muse is no longer re-created empty, so moving it back keeps saving in the same place
  * When the model catalog lists no visible model, Muse now starts on the newest hidden model it grants you and names it in a startup notice, instead of stopping with "model catalog has no visible models"
  * After a crash, a question the agent was still waiting on can be answered even when earlier work in the session was compacted
  * After a model switch makes a chat unable to continue, Muse now says why and that starting a new session continues the work with this session's history kept, instead of only saying the turn could not prepare the conversation
  * A session started by a newer Muse no longer disappears from session lists while an older Muse process keeps running on the same machine
  * A session whose first prompt is very large, for example a log file of several megabytes, no longer drops out of the session list in apps that list your sessions, and you can still resume it and send more prompts; the session title shows the first 1,000 characters of that prompt
  * A prompt queued through the session protocol while a finished turn's follow-up waits to start now reports its own turn, so a client that waits on that turn gets its answer
  * Subscriber sessions no longer fail with "Model not found" when the model list arrives after sign-in
  * When a Workflow finishes after its script handled a failed agent call, Muse no longer tells the agent that the Workflow failed, so the agent no longer reports a finished Workflow as failed
  * When a long thread goes over the model's context window, the automatic smaller retry now drops enough older messages to fit instead of being refused again
  * After a session storage error clears, a Workflow agent that already finished no longer shows as scheduled or running again when the Workflow settles
  * Skill reminders no longer steer the agent onto a different skill when a skill it already loaded covers the same step
  * `muse mcp login` works after adding the first server to a fresh config
  * Fixed re-loading a chat's failed view while a tool streams output, which could fail with `projectionRebuildFailed`
  * Stopping a turn over the session protocol while a shell command's second permission ask is open, after you allowed the first one, no longer makes every later prompt in that session fail with "approval replay failed" or stay queued
  * `muse attach <session>` from a terminal to a session a `muse serve` host is running now says at once that a terminal can't join it yet and to keep using the window that runs it, instead of opening the resume picker and reporting the session as already in use
  * A chat whose automatic compaction keeps failing at the context limit no longer pays for a new summary on every request; after 2 failures in a row, Muse stops automatic compaction for that chat until a compaction works or you reopen it, and `/compact` still works
  * A session whose recent turns hold many full-size images, such as dozens of screenshots, can still be resumed after its context fills up; before, the compaction that followed could leave the session impossible to resume. If automatic compaction stops because those images make the compacted context too big to save, the stop notice now says so
  * Resuming a chat no longer repeats subagent completion messages or shows new child work as finished
  * When you report that a change does not show up in your own run, the agent is now prompted to trace the code path you ran instead of stopping at setup or flag steps
  * When a reminder such as a goal keeps a turn going after its answer and you press Esc while Muse is thinking again, the answer now shows Interrupted under it
  * A session no longer skips a compaction checkpoint when a Goal turn ended while its Workflow kept running and later finished
  * Forking a chat that contains an empty turn whose start was not recorded is now refused with a message saying why, instead of creating a fork that fails to open
  * In a compacted session, an image prompt that you send after you reopen the session now stays in the model's context after the next reopen, and `/compact` works again in that session; you cannot yet rewind to that turn or fork from it
  * IDE and other session-protocol clients now show the same warning as the terminal when a paused workflow is left out of a saved context checkpoint (`NoticeOrigin` gains `workflowCheckpoint`)
  * A prompt with an image is no longer dropped when the context is compacted at the start of its turn, so the agent answers that prompt instead of the previous one
  * A fork whose seed would fail to load elsewhere is now refused at creation with a clear error instead of publishing and then failing to open
  * Fixed a race where re-loading a chat's failed view during a running turn could fail with `projectionRebuildFailed`
  * A `session/resume` check (`admitOnly: true`) no longer makes the checking client a driver of the session, sends `session/driveChanged` (experimental) to its other clients, or re-sends it the session's pending approval and user-input requests; a `session/resume` without `admitOnly` still joins the session's drivers, as before
  * In `muse serve`, leaving a chat that another connected client is driving no longer stops and unloads it under that client: `session/leave` answers `sessionInUse` and the chat stays loaded
  * Aborting `Session.run` in the TypeScript and Python SDKs while its turn is still queued and the host is busy now keeps taking the turn back, so the turn no longer runs after the abort; in Python, cancelling again returns at once while the take-back still finishes
  * A Workflow resume that stops because an agent's saved start record is damaged now reports the plain reason and next step in its result and in the Latest error row, not only an error code
  * The "session log flush degraded" note at the end of a turn no longer goes missing when a queued message or a model, approval or reasoning-effort change was refused once because a save had failed earlier in the turn
  * The first message you send after an automatic compaction finishes in the background now builds on its summary, instead of requesting another summary and dropping the recent turn that summary kept
  * Through `muse serve` and the SDKs, a subagent that was interrupted and resumed no longer shows its earlier run's late result as its own while the new run is working
  * Branching a forked or side session right after it compacts, before its next message, no longer fails with a fork seed count mismatch
  * A session running Workflows no longer gets stuck unable to save its context when a Workflow capacity record has lost its launch record; that one Workflow can no longer resume its children after a restart, and the session keeps saving and continuing
  * Preserve subagent Stop information when reopening a chat
  * After a crash, a subagent's earlier turns show a monitor's own recorded end (ended, timed out, or failed with its reason) instead of `stopped` when the monitor finished just before the crash
  * The queued input panel no longer says "your input still works" when message updates fail
  * Workflow scripts preserve their complete return value, including partial status and remaining work
  * Rewinding to a turn whose pasted image can't be read now says the image couldn't be read and that you can retry, instead of saying the conversation changed
  * Resuming a session after two or more successful `/compact` runs no longer shows a false "runtime closed before context compaction completed" warning
  * In a long `/goal` session, pausing, editing or otherwise changing the goal while Muse compacts the conversation no longer leaves that compaction without a resume point
  * Resume paused Workflows while preserving completed child results
  * A compaction no longer skips its checkpoint when a tool result was saved to the run but not to the session log


  * The built-in `browser-game` skill finishes games built from long design documents faster: the first critic plays the game as soon as it runs, before the art is in, and the second and third critic rounds play the same copy at the same time
  * When a background task's status can no longer be read (for example, a finished subagent whose session log is gone), the TUI stops retrying it several times a second, so an idle session no longer keeps a CPU core busy
  * Resuming a long session without a saved checkpoint no longer opens one background thread per finished shell command, so memory and startup work no longer grow with the session's command history
  * Resuming a long session no longer scrolls the whole history through the terminal; it shows the newest part that fits the terminal's scrollback, with a note that earlier conversation is not shown
  * An idle session no longer holds a CPU core while an older Muse Code version runs on the same machine; the two versions no longer keep rebuilding each other's saved-session list
  * Long-running sessions use less memory while the session list refreshes its index of large past sessions
  * Resuming a long session recorded by an older version uses less memory, because model instructions and context settings repeated on every run are kept once instead of once per run
  * Resuming a long session uses less memory, because background-task and subagent records read back from the session log are no longer kept twice
  * Resuming a long session uses less memory, because the subagent view no longer keeps its own copy of every past event
  * Resuming a session with finished subagents uses less memory, because reading a subagent's task state no longer keeps that subagent's whole conversation loaded
  * An open session that has run subagents or workflows uses less memory, because an unused second copy of their admission records is no longer kept
  * Resumed sessions with compaction checkpoints use less memory
  * Rebuilding the session list after an update uses much less peak memory, because large sessions are no longer read at the same time
  * A session that has run many subagents or workflows uses less memory, because each small per-task record list keeps only the slots it uses
  * Refreshing the session list's index of a large past session that has no checkpoint uses less memory
  * A long session uses less memory as it runs, because model instructions and context settings that stay the same between turns are kept once instead of once per turn
  * Resumed long sessions use less memory, because each kept run event is stored once instead of once in the run history and again in the model context view
  * A session that runs commands with a lot of output uses less memory, because Muse Code now keeps each piece of command output once in memory instead of three times
  * When a long-running background task wakes the agent only to report that it is still running, the agent now ends that check quietly instead of making an extra model call to write a summary
  * Resuming a long session uses much less memory, because the session log's records are no longer kept a second time to prove their original bytes
  * Resuming a long session uses less peak memory
  * `muse serve` spends less CPU per loaded session while idle, and creating a session stays cheap with many sessions loaded
  * Resuming a long session that has no saved checkpoint needs much less peak memory while it loads, because each line of the session log is no longer held twice
  * Resuming a long session with many finished background tasks uses less memory, because each finished task's recent output lines are kept once instead of twice
  * A resumed long session holds less memory while it stays open
  * Creating a session writes its scheduled-task store with fewer disk flushes, so bursts of new sessions in `muse serve` finish sooner
  * A resumed long session uses less memory, because the task and run state kept for later appends no longer copies records the session already holds
  * Resuming a long session keeps less memory, because the live session log no longer holds a spare buffer sized for every record
  * A long session uses less memory, because the index that matches recorded copies of run and approval events keeps each copy once
  * A resumed session uses less memory, because the replay check it keeps for later checkpoints no longer holds a copy of every queued message
  * Long sessions grow more slowly in memory, because each new session record is no longer kept a second time to prove its original bytes
  * Paging through a long session's retained history no longer reads the whole file into memory before decoding it; each line is decoded as it is read
  * Long sessions use less memory, because every recorded step of a run takes less space in memory
  * Long sessions that run workflows use less memory, because a workflow subagent that fails or ends without a result no longer stays loaded after the workflow reads its outcome
  * Long sessions that run workflows or subagents use less memory, because the workflow view now keeps only each agent's tool calls and token usage instead of its whole run
  * Long sessions that run workflows or subagents use less memory, because a finished subagent's conversation is no longer kept loaded after it was last read
  * In a long chat, Muse sends your message sooner after you press Enter: the work before each request no longer repeats once for every installed skill, so it stays close to a fresh chat's


  * `session/read` shows which connected client currently drives a session (`driveHolder`, the holder's `initialize` name and version; absent when nobody live holds it)
  * A failed turn's error now carries `requestDenied: true` when the provider refused the request, so session protocol clients can show "Request denied" instead of a generic model failure
  * Permission profiles can now allow, prompt for, or deny Unix-socket access per path, and a refused Docker socket connection explains the sandbox block with the way out
  * Startup names the effective approval mode when `--yolo` was requested but a restrictive permission profile took effect
  * `session/read`, `session/list` and the `session/resume` result show which client last resumed a session over the wire (`resumedByClient`, the resuming connection's `initialize` name and version, recorded durably on the resume marker)
  * `session/resume` accepts an optional `modelId` that overrides the retained model for that resume — over a stamped label or pin — and recovers an otherwise-unresolved label binding
  * `session/start` accepts an optional `previousSessionId` that records which session the new one replaces, even when that session no longer exists
  * Settings-listed models can name a separate background model for reminders and reviews
  * When the approval judge escalates to you instead of deciding, the approval card now shows the judge's reason as one short line under the command, so a risky request is harder to approve by reflex
  * `session/list`, `session/read` and the `session/resume` result show which session opened a worker session (`spawnedBy`: the opening session's id plus optional project and thread labels, recorded once when the worker's first session starts)
  * `session/start` accepts an optional `spawnedBy` (the opening session's id plus optional project and thread labels); the host records it once as the new session's opener and serves it back as `spawnedBy` on `session/list`, `session/read` and `session/resume`
  * `muse session-message list --json` rows carry `spawnedBy`, the session that opened each listed worker session (its id plus optional project and thread labels), read from the same session index `session/list` serves


  * An older Muse build cannot open a chat whose permissions were reset because part of its saved permission history was lost or damaged; update the app to open it (other chats are unaffected)
  * `muse serve --preset` applies the preset's prompts and run settings, accepts presets defined with `-c`, and keeps the preset chosen at startup after login
  * New features in a project the agent built earlier in the same session no longer start with a failing test, and reported bugs still get a regression test
  * Inside tmux, Muse now reports its program status (OSC 7501) without waiting for the terminal to answer, so iTerm2's tmux integration (`tmux -CC`) shows whether a session is working, waiting for you, or done; a client that attaches later sees it once the attach resizes the window or the status next changes
  * Permission profiles that prompt before socket access keep prompting after a session is reopened, and opening such a session requires the latest app version
  * When an answer compares several things in a table, the detail that does not fit the table now comes as short paragraphs or list items instead of one long block per item
  * Resume checkpoints of long sessions no longer keep every finished Workflow's child-capacity records, so they stay smaller; opening a session compacted this way needs this app version or later
  * When Muse Code double-checks its work after giving a final answer, it now reports the result of the check in a sentence or two instead of repeating or extending the answer
  * Long `/goal` sessions that start sub-agents keep their resume checkpoints small and resume quickly, instead of carrying every step since the first sub-agent started
  * When you ask for a plan in a file and say what the chat reply should contain, Muse Code saves the plan and replies only as you asked
  * Overviews, explanations, comparisons, and answers in a format you asked for no longer open with a top-finding line; reports on work Muse Code did still lead with the main finding
  * When branching a conversation through `muse serve` fails because a session file could not be written, the error now names the step that failed, the kind of path and the operating-system error instead of only `WriteFailed`
  * `initialize` now refuses a `clientInfo.name` longer than 64 characters, with the same `invalidParams` error a malformed name already gets
  * Compaction checkpoints keep rejected commands in a smaller form; chats whose checkpoint holds one require a compatible app update, and older versions cannot open them
  * `/feedback` shows how big the session record is before you agree to attach it, and notes when it will be trimmed
  * The built-in `browser-game` skill builds games from long design documents with an art-director subagent, which makes the art and ships it in the game folder while the game is built, then runs three critic rounds that play and review the game; short game requests stay light
  * Apps that show tool activity now see a tool call while a pre-tool hook is still deciding on it, marked as held
  * When a task gives a reference image, the Blender skill now runs a required critic loop of blind reviews and fixes, as a workflow where available, so renders match the reference more closely
  * Models that support max reasoning effort now use it by default when you have not chosen an effort, including future models
  * Reopening a compacted session through `muse serve` (`session/read`, or `session/resume` when it returns inline or snapshot history) now shows the earlier conversation as one collapsed earlierHistory item holding the checkpoint's recent messages, followed by what came after, instead of replaying history from before the checkpoint. Clients that do not know the item kind show its fallback line


  * **Security:** Sandboxed Linux commands can no longer rewrite kernel helper settings under `/proc/sys`, even when Muse itself runs as root
  * A follow-up task sent to a subagent that finished before `muse serve` restarted no longer stops before reaching the model when MCP servers are configured
  * After a brief disk error interrupts one background save, the next save on the same chat clears it and goes through, instead of being refused until restart
  * A session waiting on a finished background task now wakes when the task finishes instead of staying stuck until you intervene
  * When a background context summary fails or is too large to use, Muse Code no longer pays for a new one every turn; it retries only after the conversation has grown well past the failed attempt, including after the session is reopened
  * Restore resume for older Side chats while preserving their history and permission settings
  * Preserve active tasks when compacting a conversation more than once
  * While a storage error lasts, a periodic save that has to be skipped no longer ends the turn when the note recording the skip cannot be written either; the error is logged and the turn goes on
  * Resuming a session saved by an older version no longer offers Workflow; start a new session to use it
  * `/new` or `/clear` right after cancelling a run no longer exits with a missing-file error
  * On Windows, sandboxed shell commands now start in the workspace when it is inside your user folder, so relative paths no longer resolve under the PowerShell install folder
  * On Windows, Ctrl+V pastes copied text into the prompt in consoles that pass the key to Muse, such as the classic PowerShell window, instead of reporting that no image could be attached
  * Forking a chat with `muse serve` on Linux works again instead of failing with "file birth time is unavailable"
  * The `game-3d-visuals` skill now stops its pipeline loop when you ask it to stop, open the file or change course: "open it" opens the file (or says it is not ready yet) instead of waiting for the running stage, and a comment such as "thanks" lets the pipeline continue
  * Fixed workflow instructions that did not match the current session
  * A sub-agent started from a `/goal` chat saves its history again when it compacts, so it can be resumed from that point
  * The built-in `python-env` skill tries a container image, conda channel or prebuilt wheels that the user or the project names before compiling a dependency from source
  * A chat in which one record of a turn could not be written to disk, even after a retry (for example on a full disk that stayed full), can be forked, side-chatted and rewound again; that turn is left out of the new chat, and Muse says so once
  * Resumed sessions with a recorded selection keep the model you selected instead of switching to a default
  * After resuming a compacted session, follow-ups and waits on a subagent no longer fail once a shell command ran after the compaction
  * Reopening a chat whose saved view fell behind, for example after a cancelled turn, shows its latest turn instead of an older one
  * A subagent's transcript that a restart cut off reads again as soon as its parent session resumes, with no action on the subagent
  * Sessions where an older Muse Code (1.4.5 or earlier) recovered an interrupted workflow save context checkpoints again, so compaction is no longer skipped or dropped in them
  * A forked chat whose saved history has an unreadable part, and where the start of one of its own turns could not be written to disk, no longer refuses every message after it is reopened, forked or side-chatted; that turn is left out, and Muse says so once
  * A session saves its history again when it compacts after a Workflow's agents were skipped or retried more than 128 times, so it can be resumed from that point
  * Background work status survives a restart after correcting a missing Workflow name
  * A session with a lost permission change now refuses to resume when its safe permission reset cannot be enforced, instead of opening with silently dropped Deny rules
  * A chat in the app or `muse serve` that was closed while a workflow was running saves its history again after it is reopened
  * When you tell the `game-3d-visuals` skill to stop or exit while its pipeline runs, it now also stops the running background stage (unless you ask it not to call any tools), and a stage that finishes after you stopped no longer starts the next one
  * Stopping a background task or Monitor from `/tasks` just as it finishes now records the stop right away instead of dropping it after a 30-second wait
  * A chat in which a reminder for one turn could not be written to disk, even after a retry, can be forked and side-chatted again; that turn is left out of the new chat, and Muse says so once. Rewinding such a chat is still refused
  * Rewinding past a message you sent while the agent was busy no longer leaves the new branch stuck refusing every message and showing that message as still queued
  * Resuming a compacted session with `tbh exec --session-id` keeps its subagents, so following up with, waiting on or checking a subagent no longer reports it missing
  * Keep unknown Workflow result references unchanged
  * Complete Workflow reports remain readable when their preview is shortened
  * MCP servers start again when you resume a session after it was compacted, instead of every turn failing with "MCP startup audit failed" or the MCP tools going missing
  * A forked chat whose copied checkpoint can no longer be replayed (written by an older build, or slightly damaged) opens, forks and side-chats again with its copied history rebuilt; only history that truly cannot be read is left out, and Muse says so once
  * A Workflow paused just as it finishes now stays paused, instead of also reporting a finished result after the pause
  * A deactivated Muse Code app now names the server reason instead of telling the user to log in again
  * `muse serve` refuses to reopen a session whose automated reviewer this host cannot prepare with the `permission_profile_reviewer_unavailable` reason instead of a generic internal error
  * A chat in which a reminder for one turn could not be written to disk, even after a retry, can be rewound again; that turn is left out of the new chat, and Muse says so once
  * When a full disk could not save a task link, a monitor line or, in most cases, a named workflow launch, compaction checkpoints now keep working without restarting the chat
  * Cancelling, force-sealing or stopping a subagent whose own background work is still being killed no longer reports it done early: the result arrives once that work has ended, a cancel that cannot finish yet fails with a typed error naming the task, a stop answers `stopping` until then and is recorded once the jobs are dead
  * After a resumed session, following up with a subagent started before the conversation was compacted works again instead of failing the subagent with a missing ownership error
  * A chat in which two different kinds of record could not be written to disk can be forked and side-chatted again; both turns are left out of the new chat, and Muse says so once for each
  * Restore native MP4 and MOV video reading for supported models
  * Sessions with an earlier video read keep working when the current model, provider or video setting can't send that video
  * A denied cross-origin redirect no longer replaces the stored session for an Agent plugin's MCP server, and redirect grants no longer match non-HTTP(S) origins
  * Reopening a session no longer fails when a turn after a compaction reuses rules or instructions from before it
  * Background task output now wakes a waiting session instead of staying queued until you intervene
  * Resuming a session whose worktree was deleted now recreates it on hosts without an enforceable creation sandbox when you already trust the source repository; untrusted repositories still refuse
  * Built-in skills the model loads on its own now name tools the way the model is offered them, so it calls them by the right name
  * A session started by another app now takes its title and first-prompt preview from the prompt as it was shown, not the app's wrapper text, so it no longer appears with raw JSON as its name; a session that starts with a skill or image is titled by its display form (its typed form, or [Image 1] for an image-only start)
  * Saved Workflows can run again from their local script paths on Windows
  * Agent no longer repeats a question you already answered in the same conversation
  * Keep recovery guidance intact in long background Workflow results
  * Preserve the specific failure reason when a subagent fails
  * A chat reopened on an older build, whose log saved two background-result notices at the same spot, keeps saving compaction checkpoints in the running process instead of refusing them until the next reopen
  * In the terminal app, resuming a chat whose saved history lost a record after your last permission change (without a permission flag) now reopens it with a reset to the narrower of the default and your surviving profile — or to `:read-only` when the two are crossed — and a warning, instead of refusing it; a resume with no safely-resettable profile is still refused
  * Resuming a `muse serve` session after Muse Code exited unexpectedly no longer shows the interrupted run's work as still in progress
  * After a session reopens from a compacted history, retrying an approval decision, a question answer or a queued-message removal returns the original result instead of handling it again
  * After a crash, `muse serve` no longer asks again about tool calls that were waiting for approval and no longer runs an approved call by itself; the interrupted calls are closed and a call the model makes again gets the normal permission check
  * Branching a conversation on Windows no longer fails with a write error
  * When more skills are installed than the startup skill list can show, the agent can still find the ones left out by looking one up with part of its name or description
  * Plugin MCP servers approved in review can now sign in through `muse serve` as well as `muse mcp login`, instead of being refused as plugin-managed
  * Retrying a workflow child skip or retry with the same command id after a restart returns its original result; chats whose checkpoint holds such a result require a compatible app update, and older versions cannot open them
  * Recovered Workflow children release unused capacity reservations, and conflicting attempts get a clear restart error
  * A resumed coordinator lane whose session takes a moment to redraw now still receives its handover brief and answers, instead of going silent
  * Reopening a subagent chat keeps replies from earlier work
  * Tell the main agent to read complete Workflow reports before answering from a shortened preview
  * A long run no longer fails with "Origin read requires valid checkpoint-suffix or origin-preserved full-replay authority" when a tool result's saved copy has to be re-written after context compaction
  * A long-running served chat whose earlier checkpoint was saved together with a compaction keeps saving checkpoints instead of refusing every one after a reopen
  * Very long sessions no longer stall while compacting a conversation too large to summarize at once
  * A finished background task now wakes a waiting session even when an earlier wake was lost
  * Work status checks now show a short work ID once instead of repeating the full ID in the header and the status card, and listing background work shows item labels when present (else a short work ID) instead of raw JSON
  * Preserve background command results in session history after a recording error
  * A background task that keeps running through several compactions no longer shows as invalid after you reopen the chat
  * A side chat reopened after it compacted no longer re-reads its whole history each turn, so damage in older history no longer stops it
  * In the terminal app, resuming a chat whose saved history lost a record with a permission flag (for example --permission-profile or --sandbox-network) now applies your chosen permissions as the `lost_record_reset` commit that drops pre-loss grants (after the reset, or in its place when the reset is not allowed), and one warning that your chosen permissions apply. A pick the retained managed pin refuses, or a reset `:read-only` cannot be shown never wider than both profiles, still refuses with no reset and no warning
  * Deleting `session-index.db` while Muse Code runs no longer makes the session list fail or crashes the app; the index is rebuilt with fresh files
  * Opening a side chat over the session protocol no longer intermittently reports the new session is already in use
  * A parent agent can now read a subagent's whole final answer instead of only its first 512 characters, so it no longer spawns extra agents just to read the rest
  * Compaction avoids copying preserved user messages into its automatic history notes
  * A model response whose tool-call signals disagree on the tool name or call id now retries that attempt instead of ending the whole run
  * After a crash, a resumed client's subagent rows no longer show a recovered child as running, and its child-view composer correctly reports the thread as read-only instead of attempting a send the host rejects
  * Rewinding to an earlier turn no longer fails after a compaction that ran while a finished background task's result was still waiting to be delivered
  * A fork or side chat that compacted no longer writes later checkpoints that hide the compaction, so its next resume still starts from the checkpoint
  * Compaction handoff summaries now preserve operational state-to-action triggers (standing duties with their exact command) verbatim, so a duty like starting a bot once an approval arrives survives context compaction instead of being summarized away
  * In a session resumed from a checkpoint, running `/goal set` while a turn was running could cancel the new goal turn and then refuse every later message with "Message not sent — saving failed"; the goal turn now starts and later messages go through
  * Muse is told when the permission mode changes mid-session, so it stops insisting it is still on the launch mode after switching to Unrestricted
  * Pasting an API key into a logged-out session now shows the contributor models in /model immediately, instead of only after a restart
  * After context compaction summarizes a skill body away, the skill reminder can offer that skill again instead of treating it as already read for the rest of the session


  * Resumed and long-running sessions use less memory, because saved copies of session records made mostly of structured data are kept as compact text instead of an expanded in-memory form
  * Long sessions use less memory, because each saved run event takes less space in memory
  * Resumed long sessions use less memory, because each run's model instructions and context settings are kept once in memory instead of being copied for every run
  * Resuming a session with subagents no longer re-reads a subagent's history from before its last compaction
  * Typing in long sessions with many subagent runs stays responsive, because the subagent tree no longer re-checks every delivered result against every run on each frame
  * An idle session no longer re-reads the whole session index every two seconds, which removes a constant background disk read on machines with many saved sessions
  * Resuming a long session that has many subagents and no saved context checkpoint is faster, because checking each subagent log for a checkpoint no longer parses every record


  * On macOS and Linux, permission profiles extending `:ask-me` with filesystem `deny` rules now enforce them: workspace-root deny globs (`**/*.pem`) and absolute/`~/` denies refuse matching reads and writes, and sandboxed shell access to matching paths that exist when each shell command starts (files created mid-command under a deny glob are not covered on Linux — macOS enforces globs live through Seatbelt regex with no snapshot window; a deny on a not-yet-existing path is masked at its first missing component), instead of being silently ignored, while the profile keeps its write grants elsewhere
  * `muse usage` shows your subscription allowance (window and weekly use, reset times, tier) without running a model turn; `muse exec --json` reads it too when the run saw no usage update
  * Desktop and other connected clients offer the same third-party models as the terminal model picker
  * Added a built-in `visual-coding` skill: for a 3D page, a browser game or Blender work, it points the agent to the one built-in skill that owns that kind of work before any code is written, so one request no longer runs two competing build processes
  * Warnings near your usage limit show the remaining allowance and reset time above the message queue


  * `/game-3d-visuals` now runs its plan, build and review as three steps and posts a one-line result to the todo list after each
  * When cleanup after a finished turn keeps failing (goal accounting or the live turn state), the chat now shows one "cleanup failed after this turn" warning naming what gave up, instead of failing silently. It shows right after that turn, or the next time you open the chat if you have already moved on to another turn (in the rare case that the warning itself could not be saved, it shows only while you are still on that turn)
  * `--yolo` keeps the `request_user_input` question tool and enables async questions instead of withholding them; pass `--disable-request-user-input` for runs that should ask nothing


  * **Security:** Sessions in untrusted workspaces no longer receive project rules recorded by an earlier trusted session
  * **Security:** Session worktree recovery now enforces the same protected paths as the rest of the session
  * **Security:** Served sessions in workspaces you have not trusted no longer run workspace status checks or Sapling snapshots, and sessions that never establish trust now fail closed instead of inheriting trusted behavior
  * **Security:** When `muse serve` resumes, forks or opens a side chat from a chat whose saved history lost a permission change, the chat no longer reopens with older, wider permissions: it resets to your defaults, keeps your saved settings when they were stricter, or switches to read-only when the two cannot be safely combined, and "allow for this session" approvals given before the loss stop applying. A permission profile you choose when resuming such a chat applies after the reset, or in its place when the reset is not allowed. When no safe reset exists, or managed policy forbids it, the chat refuses and asks you to start a new chat
  * A chat whose tool result could not be saved (for example on a full disk) can compact again right away, and after a restart that turn is kept with the result shown as lost, instead of disappearing
  * Notes sent to a subagent over a remote session keep their plain summary
  * Removing a queued message with `turn/unqueue` now works when the message is waiting behind an internal turn, instead of failing with `missing_run` and running the message anyway
  * Session names you gave earlier show up again in the session list and work with `muse resume <name>`, read from each session's own history
  * `/feedback` uploads with a very large session record no longer fail; the record is shortened to fit and the shortening is noted
  * When a chat's file could not be read while loading it for a save (a brief I/O error), the chat goes back to saving its progress once the read works again, instead of staying unable to save until restart
  * Stopping messages say whether a workflow or a background command was stopped
  * Long `/goal` sessions save their resume checkpoints again, so they stay compact and resume quickly instead of slowing down after every compaction
  * A forked chat where the start of one of its own turns could not be written to disk keeps working after it compacts and is reopened; that turn stays left out, and Muse says so once per reopen
  * A chat that messaged a subagent and then ran several tools at once no longer stops saving checkpoints for the rest of the session
  * Fixed automatic compaction losing Monitor messages after a model response ended early
  * A prompt that looks like a session-message envelope no longer stops later sessions from saving resume checkpoints
  * A forked chat where the start of one of its own turns could not be written to disk (for example on a full disk) saves checkpoints again after a restart; that turn is left out, and Muse says so once
  * After a subagent message or other background record could not be saved to a full disk, compaction checkpoints work again without restarting the chat
  * `session/leave` with `stop: true` no longer releases a session while one of its workflows cannot be stopped (its stop record is in conflict); the leave fails and the session stays with its host, including when you retry it with a new command id; until the host process restarts, such a leave keeps failing (a known limitation)
  * The todo list now stays on screen while a background workflow is still running, instead of disappearing as soon as the turn that launched it ends
  * Notes waiting on a busy subagent now show Queued rows while they wait
  * After a brief storage error in the middle of a task, the chat goes back to saving its progress at the next checkpoint once the error clears, instead of waiting for the task's next tool call or its end
  * After a brief disk error interrupts one background save, the chat goes back to saving its progress once the error clears, also when the save had fully reached the disk or belonged to a side chat
  * Loading a forked chat in the app or another client, where the start of one of its own turns could not be written to disk, no longer blocks its checkpoints; that turn is left out, and Muse says so once
  * A chat forked from a compacted chat, where the start of one of its own turns could not be written to disk, can be reopened and continued; that turn is left out, and Muse says so once
  * A compaction that runs while a background task's save is still unconfirmed now saves its checkpoint (keeping the older history until the task's save resolves) instead of skipping it
  * The `game-3d-visuals` skill now names each of its pipeline runs, so its first launch is no longer refused and retried
  * Usage limit stops explain when you can continue, and denied requests retain useful error details
  * Pausing a Workflow that has just finished now reports that it already finished and shows its result, instead of leaving the Workflow paused with no result
  * The peer message timeline no longer shows as unavailable after a session accepts a message automatically


  * Context that hooks add after a prompt or tool call now stays in the conversation where it arrived, so a new hook rule no longer makes the whole conversation re-process on the next model call
  * Reduce repeated session-log bookkeeping while disk writes are failing
  * Starting the app or `muse serve` while other sessions are running uses much less memory, because listing sessions no longer keeps a full copy of each running session's history


  * Added a built-in `browser-game` skill for building playable browser games from a brief: it sizes the work to the request, plays the game with real input before handoff, and for a long design document runs up to three rounds in which a fresh critic plays a copy of the game against a checklist and the brief's rules, fixing what each round finds
  * Permission profiles can open chosen local development ports to sandboxed commands with `network.local_ports` (`allow`, `ask`, or `deny` per port); `ask` prompts for each connection on Linux and once per session on macOS; a loopback entry in `network.targets` is now rejected, so move it to `network.local_ports`; an older Muse build cannot open a chat that saved local-port rules or a managed local-port limit, so update the app to open it (other chats are unaffected)
  * Choose a run preset when starting a session host with `muse serve --preset`


  * After you allow a network request once, the same non-interactive command's later requests to that exact host, port, and protocol no longer ask you again while it runs
  * Chats containing saved continuations of finished subagents require a compatible app update; older versions cannot read them
  * Better guidance for carrying research findings and notes into final reports
  * An older Muse build cannot open a chat whose permissions were reset because part of its saved permission history was lost or damaged; update the app to open it (other chats are unaffected)
  * `/game-3d-visuals` finishes in about half the time: it skips the separate visual-plan review and runs one render-vs-reference fix round by default
  * Tiny text, style, or config changes, throwaway prototypes, one-file scripts or pages, and requests for a quick result no longer start by writing a failing test; other fixes run the broad test suite once after the last edit and post a status line during long test runs


  * **Security:** Deny rules now cover paths that do not exist yet in sandboxed shell commands, blocking their creation without leaving anything behind
  * **Security:** Shell and file tools refuse a workspace root that no longer resolves to its recorded location instead of following it to a new target
  * **Security:** The Sapling commands the harness runs for you (workspace snapshots, session worktrees) now run inside the sandbox instead of directly on your machine, and session worktrees refuse to run Sapling in a workspace you have not trusted
  * Shell commands can write under every workspace root a session protocol client grants with `workspaceRoots`, not only the primary root
  * Startup warns again when the configured Bubblewrap path is unusable instead of hiding the sandbox-unavailable notice
  * When a Workflow pause or stop keeps an agent call from starting, its Recovery line and its failed row now say so instead of calling it an internal error and asking for a `/feedback` report
  * A chat whose tool call could not be written to disk (for example on a full disk) while its result was written can now be forked or given a side chat after a later checkpoint, instead of the fork failing
  * A Workflow agent call whose Agent Definition asks for a model this session doesn't offer now runs on the session's model instead of failing, and the main agent tells you which calls ran on which model
  * After a `session/leave` times out, reading that session on the same host works again once its runtime has stopped; until then the read reports that the session is still stopping
  * A `session/leave` whose accepted reply cannot reach the client now fails at its deadline, instead of holding the session until the connection closes
  * The TUI refreshes the model catalog once in the background when the chosen model is missing from the cache, instead of starting a second refresh
  * Pending approvals and questions in `muse serve --no-session-log` sessions stay readable after the agent starts a subagent
  * `session/leave` with `stop: true` now stops a running workflow before it hands the session over, so resuming the session no longer offers to recover the workflow you stopped
  * Subagent crash recovery reports missing tool results as unknown without automatically rerunning the calls
  * Over `muse serve`, resending a finished turn's `turn/start` with the same command id after a restart returns its original reply instead of a command id conflict
  * When a finished reply or a subagent result cannot be saved, Muse retries briefly, then shows a clear error that says why new messages are refused instead of retrying silently every second
  * `/permissions` now names why a permission change could not be saved
  * When a sandboxed shell command fails writing outside the session's writable roots (for example a cache under the home directory failing with `Read-only file system`), the failure now explains that the sandbox blocked it and names the `workspace_roots` grant, a one-time unsandboxed run, and workspace-or-`/tmp` cache options, instead of the raw filesystem error
  * In the terminal app, a chat where the start of one turn could not be written to disk (for example on a full disk) no longer loses every later checkpoint after a restart; that turn is set aside, and Muse says so once
  * Sessions wake once the blocking run settles after a background task finishes while the session is busy
  * Rewinding to before a turn that failed, or whose end could not be saved (for example on a full disk), now works instead of every attempt being refused, and a turn that can never be rewound is shown as unavailable instead of offered
  * Opening a subagent's detail view now loads the child's transcript from the child's own session and keeps it live while open
  * Keep long requests running with their full context when compaction fails
  * When a Workflow pause or stop keeps an agent call from starting, its Recovery line and its failed row now end with what you can do: "Start the Workflow again if it is still needed."
  * Rewinding to a turn after one that was still running when the chat saved a checkpoint now works, instead of every such rewind being refused after you confirm it
  * Goal sessions waiting on external work wait on a change watcher instead of appearing stopped
  * Stopping background work from a notification now works instead of reporting it was not found
  * A chat that lost two saves in one turn on a full disk (a tool result, then the next tool call) can be reopened again; the affected turn is set aside instead of blocking the whole chat
  * A prompt sent while the session view is stale-idle steers into the active background delivery over the session protocol instead of starting a duplicate fresh run
  * `/game-3d-visuals` now starts on its own only for polished 3D work (a reference image, Blender, or an explicit high-fidelity ask); quick 3D pages and games are built directly instead of waiting on its multi-agent pipeline
  * Rewinding to a turn after the conversation was compacted now works, instead of every such rewind being refused
  * Keep interrupted startup from leaving a partially created session
  * A subagent stop that was interrupted right after it took effect no longer leaves that subagent stuck: the next open completes the stop's record, and if that record cannot be written the session still opens and the next open retries
  * Startup fails with a clear error when the configured Linux sandbox helper path is unusable instead of silently starting unsandboxed
  * After a crash, a message you sent to replace Muse's current reply, or one Muse showed as queued while it was busy, is no longer treated as done: retrying it now says it was abandoned instead of claiming it already ran
  * Apps built on the Muse SDKs now see the new turn a Replace starts as the running turn (the session snapshot's `activeTurn`) instead of no running turn
  * In apps that open chats through the Muse session server, a chat where the start of one turn could not be written to disk (for example on a full disk) no longer loses later checkpoints after it is reopened; that turn is set aside, and Muse says so once
  * Fork and side chat no longer fail with an internal error when the system is under load
  * Forking a session at an earlier turn keeps exactly the turns up to that turn instead of refusing the cut (some compacted sessions and forks of forks still refuse the cut or fork from a later turn, and a cut that keeps no turns of an older session still refuses while that session is open)
  * After a reply or an ordinary tool result could not be saved to a full disk, compaction checkpoints work again without restarting the chat
  * Fixed degraded session recovery losing the latest workspace root set
  * After a mid-reply compaction, the TUI no longer fires a needless second auto-compaction on the stale Blocked pressure reading
  * Hooks set with `muse serve -c hooks.…` now run in served sessions instead of being silently dropped
  * `pip install muse-code-sdk` now also installs its companion wire-types package, so `import muse_code` works in a fresh Python environment
  * When one write to a side chat's file fails (for example on a full disk), the main chat keeps saving its progress and can still be forked once the problem clears, instead of staying unable to save until restart
  * The first manual compaction in a side chat now works, including after resuming it
  * A user review gate now explicitly defers outward-facing actions until post-inspection approval, so bounded steps stop instead of running ahead into tracker and chat writes
  * Idle sessions reliably wake when a background task finishes
  * `/plan` on a small change now plans instead of implementing it — the skill keys the explicit case on how its body arrived, so implement-shaped task text is read as the planning subject, not an implement request
  * With MCP servers configured, using `/side` before your first message (for example right after resuming) no longer stops every later message before it reaches the model; a side chat you open with `/side` now runs without MCP tools
  * A chat whose Workflow result could not be saved (for example on a full disk) and that then ran another tool now reopens in the same app session after a restart, instead of failing to open
  * When a write to a background helper session's file fails once (for example on a full disk) right after it starts, its later writes and checkpoints go through once the problem clears, instead of staying refused until restart
  * Older builds keep reading durable session records after a newer build adds a member, instead of failing the whole session read
  * A workflow that ended after its durable fact write failed no longer stays listed as running forever in the bottom work list; its row now shows the failed or cancelled result and clears after the usual grace
  * On macOS, Muse Code no longer freezes when the Keychain stops answering: it stops waiting after 5 seconds and says your login is still saved, and `muse --help` no longer waits on the Keychain
  * A sandboxed shell command killed mid-run no longer breaks the next command with the same deny rules; its leftover empty placeholder is now cleaned up automatically
  * Notes sent to a running subagent now show a Delivered row once the child picks them up
  * After a full disk, starting a new chat no longer retries the previous chat's unsaved run ending in the new chat
  * When a brief storage failure, such as a full disk, keeps the session log from saving a new Workflow agent call's start even after its one retry, only that call now fails, with a plain reason, and the rest of the Workflow keeps running; before, the whole Workflow ended
  * A chat where the start of one turn could not be written to disk (for example on a full disk) can be forked and can open a side chat again; the new chat leaves out that one turn, and Muse says so once
  * If a Workflow subagent switches model or has a wake-up refused and you cancel your next turn before it starts, the turn after it still tells you about it
  * On an ephemeral `muse serve` host, replaying the original `session/start` of a session that `session/leave` released now answers the original acknowledgement without bringing the removed session back
  * After a full disk cancelled a workflow run, a later background result on that run no longer stops checkpoints until a restart
  * Failed `/feedback` uploads now show the reason returned by the server instead of only the status code
  * When a chat is stuck retrying a save that failed, `/new`, `/clear` and other new sessions from it, local-model setup and a provider key swap now fail at once with the "saving failed … retrying automatically" message instead of waiting quietly or saving a rejection, and the same command works once the chat recovers
  * Sessions served by `muse serve` that use a goal keep saving context checkpoints, so they resume quickly again
  * A chat where the start of one turn could not be written to disk (for example on a full disk) can be rewound again; the rewind leaves out that one turn, and Muse says so once
  * Workflow guidance keeps large-result details ahead of lengthy research notes
  * When a background save to the chat file is cut short by a brief I/O error and never retried, the chat goes back to saving its progress once the problem clears, instead of staying unable to save until restart
  * Resume and history show the finished marker for background terminal completions served over the session protocol, matching the live view
  * A `muse serve` chat whose saved view on disk is damaged or unreadable (for example a torn `HEAD.json`, a missing journal file, or history a newer build wrote) is rebuilt from its session log while it is being resumed, so that resume shows the whole history instead of no history, and the chat never needs reopening
  * Reminder checks no longer repeat after their decision when a Stop or PreToolUse hook blocks them
  * Side chats retain the original conversation after a checkpoint
  * A forked chat where the start of one of its own turns could not be written to disk (for example on a full disk) can be reopened and continued again; that turn is left out, and Muse says so once
  * When one save to the chat file fails because the file could not be opened or read (a brief I/O error), the chat goes back to saving its progress as soon as the problem clears, instead of staying unable to save until restart
  * Forking a session over the session protocol no longer intermittently reports the new session is already in use
  * Quitting the TUI no longer prints internal cleanup or shutdown diagnostics to the terminal; they now go to the local diagnostic log
  * Worktree creation and cleanup stay sandboxed in unprivileged containers, using an empty read-only process view where the container refuses a fresh one
  * After a one-time storage error leaves a background task's save unconfirmed, the session's periodic context checkpoints keep landing instead of being refused until restart
  * A tool result or other chat record whose save failed while the disk was full is saved again at the session's next step if there is room by then, so a restart after that keeps it
  * A chat that was never compacted and whose saved log has an unreadable or missing line in the middle now opens for reading in apps that use the session protocol, showing everything that can be read with a notice at the spot, instead of refusing the whole chat; continuing or forking such a chat is still refused for now
  * When another agent's start could not be confirmed as saved just as a Workflow starts a new agent call, that call now fails on its own with a plain reason; while session storage is still failing, the Workflow still stops at its next save
  * When saving a checkpoint is interrupted twice in a row by a brief I/O error, the chat (and a reminder helper) now cleans up the half-written save and keeps saving its progress once the problem clears, instead of staying unable to save until it is reopened
  * Resumed sessions exit after the run finishes instead of hanging when an earlier denied tool approval predates the session's latest checkpoint
  * When the same configuration, environment or step-limit error stops two turns back to back with nothing shown between them, it now appears once while the session runs, as it already does after a resume


  * In `muse serve`, leaving a session and shutting the host down no longer reread the whole chat history to report its final position
  * Long sessions store repeated setup blocks once, so logs stay small and resume loads faster


  * Added `session/leave` to the session protocol, so a client can hand one loaded session to another host while this host and its other sessions keep running
  * Added a built-in `web3d` skill that guides building single-file 3D web pages and browser games and checking them in a browser before handoff
  * The TypeScript and Python SDKs can answer the agent's questions with `Session.answerUserInput` and `Session.answer_user_input`, including a question still open when a session is resumed
  * Agent plugins can supply MCP servers with per-server review and `muse mcp login` sign-in
  * The TypeScript and Python SDKs accept an approval handler and an approval-failure observer when resuming a session, so an approval still pending at resume reaches the handler and any failure reaches the observer
  * `muse exec --json` prints a `run.usage` line before each run ends, with the run's token usage per model and your subscription allowance
  * `muse serve` reads three environment settings for its worker threads, command admission capacity, and loaded-session ceiling; an invalid value is reported and the production value is used
  * Added `/game-3d-visuals` to drive 3D models and games from reference images, a visual spec, and a render-vs-reference acceptance loop


  * Workflow agents receive source and field labels when reading saved results
  * `/blender` now handles general 3D work in Blender, including object modeling, scene recreation from an image, animation and large environments, and ships helper scripts that work on Blender 4 and 5
  * The built-in `web3d` skill now plans each part's shape, surroundings and materials before building, and after the first working build a fresh tester subagent plays the page and writes a critique that must be closed before delivery, with a time guard on review rounds
  * ParallelGroup refusals now name the members argument and the .defer correction instead of a generic plain-data error or an internal agent identifier
  * Terminals that support program status reports (OSC 7501) now also show each monitor and background terminal a session is running
  * `/blender` can now measure a render against its reference image and check animations frame by frame for pops, sinking and objects leaving the shot, and keeps more refraction bounces so stacked glass renders less dark
  * Terminals that support program status reports (OSC 7501) now also show each workflow, subagent and background follow-up turn a session is running, and which one is waiting for you
  * Network approval prompts now start on "Yes, don't ask again this session" for that exact host and port, so pressing Enter stops the same destination from asking again
  * Auto-review no longer hands you every request to a local server on `localhost` or `127.0.0.1` just because of its address or port; it reviews them like any other action
  * Video file reads guide local frame extraction without uploading the video
  * The queued input panel says when message updates fail and that your input still works


  * Resuming a session after a checkpoint prune no longer loses MCP tool identity bindings for servers that contribute no tools in the new generation
  * A Workflow subagent that names the model your session is running now runs even when that model is hidden or missing from the model list, the same as leaving the model out
  * Avoid repeated table-formatting skill loads within a conversation
  * Side chats now record their attempts on the source session instead of dropping them, matching gate-off; a contended side still opens and a retry backfills or joins the prior outcome
  * When a context checkpoint could not be saved during a compaction, the next turn now saves it without another summary, so reopening a long session is fast again
  * Resuming a Workflow after a crash no longer reruns parallel subagents that had already finished at different times, or warns that the saved recovery state was not trustworthy, unless a subagent started before them was still running at the crash
  * Service and loop restarts verify every process against an ownership record before stopping it, so look-alike sessions are left running
  * After Muse restarts from a crash, a subagent the agent started directly (not from a workflow) that had not started running yet is no longer started again by itself; its parent gets one result saying the outcome is unknown, so it can check and start the subagent again if still needed
  * Resuming a session stays fast after a side chat was mid-tool during a compaction, or after a cancelled workflow tool could not be saved; those compactions now save their resume checkpoint
  * On Windows, plugins whose hooks start a program by a rooted path such as `/bin/bash` now install instead of failing with "plugin capability path must stay inside plugin root"
  * The Python SDK no longer stops filling a delivery gap early, or reports the session current with events missing, when an earlier gap notice is redelivered after a later one; the repeat now returns `IgnoredStaleFrame`
  * The TypeScript SDK no longer stops filling a delivery gap early, or reports the session current with events missing, when an earlier gap notice is redelivered after a later one; the repeat now returns `ignoredStaleFrame`, and `StaleDroppableMethod` gains `view/gap`, so code that matches it exhaustively needs a new case
  * Report tasks that finish during `/stop all` as already finished instead of failing the stop
  * Workflow agents now get a notice when the summary list omits earlier results, even when full results are available
  * Long sessions trim covered records at checkpoints instead of growing without bound
  * The TypeScript and Python SDKs no longer send feedback on an approval choice that does not accept it, which left the approval open; they report the new `feedbackNotAccepted` failure kind (listing the choices that accept feedback) and answer with the offered deny or abort choice so the turn goes on, and code that handles every `ApprovalFailure` kind needs a case for it
  * A Workflow subagent that names a model now runs in sessions first started on an older version, when `/model` lists that model once for your provider, instead of being refused
  * Session retention no longer gives up on a session forever when one background read of its log fails; the read is retried on a later pass, so the session still expires once it is past the retention period
  * Queued input typed while the agent was working now runs after a post-turn context compaction instead of waiting at an idle prompt
  * When a subagent runs on the session model because its configured model is unavailable, the agent that started it is still told which model ran
  * After resuming a session, `/compact` now shows its `◆ Context compacted` outcome row in the transcript instead of silently leaving the transcript unchanged
  * A Workflow resume that is refused or fails after launch now records its terminal reconciliation, so clients no longer show the Workflow as open until the host exits
  * Commands run by tools (shell, MCP calls, hooks, background terminals, `!` shell) now join the turn's trace instead of starting orphan traces, so downstream spans from tools like `meta` nest under the tool call that ran them
  * Context checkpoints are no longer skipped for the rest of a turn when a monitor or background task reports in while tools are running
  * The built-in `web3d` skill now stops checking a page as soon as you say stop or ask it to just open the page
  * When you log in while `muse serve` is running and your account still needs onboarding, turns now say what to do instead of asking you to log in again
  * After a full disk or a failed write clears, the next context checkpoint is saved instead of being skipped once more
  * A reopened chat no longer fails every compaction when a subagent delivery was saved late, just before an earlier compaction
  * When the model only says what it will do next and calls no tool, the agent asks it to go on (up to twice per run) instead of ending the turn there
  * When part of a session's saved history written after a Workflow started is missing, resuming that Workflow now stops with the reason and asks you to run that work again, instead of continuing it
  * Resume conversations with pending background results without unnecessary context limit errors
  * Tables in assistant replies draw a line between every row
  * `/fork` now works in a forked chat that was branched from a compacted chat, instead of failing with "source Goal state changed or failed validation"
  * A session whose compaction checkpoint failed and could not be rolled back no longer re-summarizes the same history on every step; it keeps each compacted summary and continues
  * A chat no longer stops saving until restart after a disk error while recording a workflow launch result
  * A `muse serve` chat reopened after a crash cut the end of its session log now shows its history, new turns and approval requests again, instead of looking stuck
  * A forked, rewound or side chat opened in the same app run as its source now saves its context checkpoints, instead of skipping them until the app restarts
  * A reviewed skill's invocation-grant resolver now survives the post-login re-arm, so reviewed `allowed-tools` keep their preapproval instead of falling back to an approval prompt after a logged-out start
  * `/compact` works repeatedly in resumed forked conversations
  * Paging more sessions into the resume picker now stays linear instead of rescanning every loaded row for each new one, so long session lists keep loading pages at the same speed
  * Resume conflict names the holding session server instead of suggesting killing it
  * Resume picker notes that sessions with no turns are not kept
  * When Muse can't read a session's saved history file, resuming a Workflow from that session now stops with the reason and asks you to run that work again, instead of re-running the Workflow from the start
  * Resuming over `muse serve` a chat first recorded under the `muse` provider label that also used a plugin recording session events now keeps its earlier reasoning instead of dropping it as another provider's
  * The TUI no longer erases the terminal's pre-existing scrollback when session rows arrive, matching gate-off
  * Pay-as-you-go sessions restore a saved contributor model remapped at startup once the subscription check answers, instead of staying on the standard-price base
  * /compact issued while viewing a background delivery now compacts the newest top-level run instead of the delivery run
  * Resuming an Auto-review session with the reviewer explicitly off now proceeds under the recorded human override instead of refusing, matching gate-off
  * A saved chat whose tool result could not be written to disk (for example on a full disk) now opens again without a restart
  * Rewinding to an earlier turn no longer fails after an automatic history-preserving checkpoint in a conversation created by rewinding with an image
  * A session left running through an auto-update now resumes with its history instead of coming back empty
  * Gate-on resume settles the session's automatic name like gate-off instead of leaving the reopen unnamed
  * A skill reminder prepared before you answered Muse's question or sent it another message is now dropped instead of reaching Muse as current advice, so Muse no longer acts on guidance your answer already settled
  * A chat whose tool call could not be written to disk (for example on a full disk) while its result was written now opens again after a restart; only that turn is set aside, and Muse says so once
  * Text you type while `/new` or `/clear` starts a fresh session no longer loses its first letter
  * When the missing part of a session's saved history includes the record of how a Workflow started, resuming that Workflow now also stops with the reason and asks you to run that work again, instead of failing with a bare error
  * Retrying `session/fork` with the same command after the host unloaded the idle fork, or after a host restart, now returns that fork and its history instead of an internal error
  * A background task that finishes after you reopen a chat no longer stops compaction from saving checkpoints when the turn that started it could not be restored
  * Session rows no longer render twice in the TUI transcript
  * /new and /clear now clear the screen immediately instead of leaving the old chat visible for seconds
  * `/usage` totals now include background work and break it out in a separate Observers row
  * A failed turn now shows its error once instead of twice when partial output arrived before the failure finished
  * Keep background work status available after reopening a side conversation or fork
  * Pay-as-you-go sessions keep a saved contributor model from the first request, instead of mapping it to the standard-price base until the subscription check answers
  * Reopening a saved chat while a background task it started is still running no longer stops compaction from saving its checkpoint, or the task's result from being recorded, when that task finishes
  * Agent no longer repeats a pending question when a background task finishes


  * In `muse serve`, reading the next page of a long agent message, a workflow child's prompt or a raw web-search result no longer rereads the whole chat while nothing new has been saved
  * Reduce repeated history scans when opening forked sessions


  * Added `/blender` to reconstruct reference images as editable Blender scenes


  * A background command that runs past 30 minutes now prompts the agent once instead of every 30 minutes; the agent schedules its own later check if it needs one
  * The transcript shows "Waiting for background task" when the agent is prompted about a long-running background command, so you can see why it started working
  * Computer Use makes fewer tool calls: it skips re-reading its own instructions, opens the app a task clearly points to without listing apps first, answers file and system questions with the shell, and does the task even when the screen already looks done
  * Saved sessions can record whether a run was still starting when they were saved; nothing records it yet, so no session opens differently today, and once a later Muse records it, Muse versions released before that one will not open such a session
  * Long analysis answers use short sentences and paragraphs instead of dense walls of text


  * **Security:** Sandboxed commands can no longer read or change sign-in details, settings, approval rules or blocked apps stored in `~/.config/muse`, `~/.config/tbh` or the same folders under `XDG_CONFIG_HOME`
  * **Security:** The git skill now refuses to hide your untracked files with ignore rules or a stash when a task only asks for a clean tree
  * A duplicate wait for a background command that is still running no longer holds the chat for its full requested wait
  * A Workflow child that stops because its start record can't be saved, or because a different start record was already saved for it, now says in plain words that nothing new ran, that the other Workflow children keep running, and what to do next
  * A Workflow task that was interrupted right after it scheduled a retry now resumes with its recorded model and effort instead of being held
  * Resuming a session whose log cannot prove its last start is refused with a message naming the broken record instead of opening silently
  * SessionStart hooks run on every resumed TUI session whose log proves its last start, reporting `resume` (or `fork` for a never-activated clone) as their source; a replayed copy that cannot prove it runs none and says so in its startup notice
  * Spawn rejection hints now explain the reason in plain words instead of internal enum names
  * Repository-wide Sapling file listings (`hg files`, `hg locate`, `hg manifest`) on EdenFS checkouts are refused before they hang, pointing at `search` instead
  * `muse serve` now shows the history of a session that Muse 1.4.8 is still running, instead of failing to read it until that session closes
  * Sessions started through the session protocol honor saved reasoning effort
  * Workflow messages and exit prompts keep the recorded name after resume
  * A monitor you start now appears in the footer and in `/tasks` right away, even when the machine is busy or the disk is slow
  * A forked chat whose history has a background-task notice delivered mid-turn now opens in apps and SDKs in more cases, instead of failing to load
  * When a `muse serve` client resumes a chat whose saved history view file was deleted, the chat shows its history again instead of none
  * Manual `/compact` now compacts sessions with MCP servers configured, instead of answering "no compactable run is available"
  * An MCP server whose process stays alive but never responds during startup now fails with `the server did not respond during startup` instead of the generic operation timeout
  * Switching a conversation between the desktop app and the terminal when they run different versions of Muse Code now catches up a short exchange made on the other side instead of rebuilding its saved history from scratch; the first open after updating from a release before 1.4.9 still rebuilds it once
  * When a resumed Workflow task's first save fails before anything is written, only that task retries instead of the whole Workflow stopping; if the retry's save fails too, only that task fails and tells you what to do next
  * A context compaction no longer skips its checkpoint when another session write lands while that checkpoint is being saved
  * Running /compact in a chat whose turns all ended before any model request (for example, a message cancelled before Muse began preparing its model request) now reports that there is nothing to summarize instead of writing a summary checkpoint that could later let the chat skip setting up its developer instructions
  * Resuming a thread whose saved history had fallen far behind now brings it up to date in that same resume, instead of showing no history and missing live replies until the next resume
  * A session whose model reused a tool call id for two same-length results no longer becomes impossible to resume or compact after old tool results are cleared
  * `muse serve` keeps answering other requests while a long session's history loads for the first time, and resuming a session that is still loading waits for it instead of reporting the session as in use
  * Subagents now honor the reasoning effort set in their agent definition
  * A turn whose final answer consists only of the "[Previous turn ended without an assistant reply.]" marker now gets one bounded re-prompt for a real reply, and the marker is stripped from run summaries
  * Compaction keeps working after you reopen a saved chat, instead of summarizing again at every boundary and eventually failing with "could not prepare the conversation"
  * The TypeScript and Python SDKs no longer mark a turn retracted, or drop its completion, when its retract is declined; in the TypeScript SDK, `StaleDroppableMethod` gains `turn/retracted`, so code that matches it exhaustively needs a new case
  * Workflow control rooms and opened results keep the recorded workflow name
  * Retrying a fork with the same command id now returns the original outcome instead of answering command_id_conflict, matching gate-off idempotency; reusing a command id with a different cut still conflicts
  * Newly saved workflow history and live updates use recorded names, with "name unavailable" for older runs that have none
  * `muse serve` keeps answering other requests while it resumes or forks a long session, opens a side chat on one, lists its pending approvals or reads one of its tool outputs, instead of stalling every other thread until that session's history is read
  * A Workflow subagent that named your session's model keeps running after a restart even when that model is now hidden or missing from the model list, the same as one that left the model out
  * Subagents use their definition's model, falling back to the session model with a notice when unavailable
  * A long goal run no longer stops early when fresh next-step guidance replaces still-active guidance after new tool work; identical guidance still stops as before
  * When `muse serve` starts with no saved model list and your account still needs a payment method, onboarding or age confirmation, turns now say what to do instead of asking you to log in again
  * The transcript no longer shows a "◆ [Previous turn ended without an assistant reply.]" row — a reply containing only that resume marker renders nothing, and a real answer prefixed by it shows just the answer
  * The bundled Three.js skill now gives a working WebGPU post-processing example instead of one that imports a file current three.js no longer ships
  * Allow subagents to process pending results while the parent waits
  * A Workflow resumed after a crash no longer shows a killed agent as still running when its relaunch is refused before it starts; the killed attempt's row now ends Failed and the Workflow completes
  * Correct `/compact` token counts when tool results are cleared or reminders expire


  * `/btw`, `/side`, and `/fork` open faster in very large compacted sessions
  * Reduce memory use when loading sessions with repeated approval records


  * `--disable-request-user-input` (TUI, `muse exec`, `muse serve`) withholds `request_user_input` from the main conversation (side chats keep it), so an unattended run never stops to wait on a question; a call naming it gets an unavailable-tool error instead. `--yolo` implies the flag on the TUI and `muse exec`
  * Every MCP `tools/call` Muse sends carries the model's tool-call id in `_meta.callId` (and the idempotency key when set), so an MCP server can correlate it with the session's tool-call item and dedupe retries
  * Session-protocol clients receive an `approval/reviewing` view event while the built-in Auto-review reviewer holds an approval, so a UI can show that the request is under review without asking the user to decide it
  * Tool-call items in `muse serve` sessions carry the words a tool declares for the call, with running, done and neutral forms, so apps can say what a call does instead of showing the tool name


  * Session-protocol clients: view cursors are now minted in the `v4:` spelling; a cursor in the previous `v3:` spelling is refused once with the standard "reopen without a cursor" guidance, and a view cache saved under the previous generation is rebuilt on first use, so no client silently skips events now that the Auto-review hold folds its own `approval/reviewing` event into older sessions


  * Sapling commands now work inside the sandboxed shell on EdenFS checkouts
  * Clear interrupt status when the interrupted run ends
  * Long sessions no longer summarize the same history again at every turn when a context checkpoint cannot be saved
  * Long sessions with an active goal that start more than one subagent compact their context again, instead of retrying a summary on every turn that never takes effect
  * Contributor-mode requests with no served model list yet now consistently carry the contributor signal
  * When `muse serve` starts without a saved model list and the provider rejects your saved key or sign-in, turns now fail with a sign-in-required error that apps can act on, and reloading the session works once the key is fixed, with no restart
  * On a `muse serve` host running the native Auto-review reviewer, an approval the reviewer was holding is handed to the human client when the turn ends before the reviewer decides, and one recovered after a host restart is presented instead of staying hidden; a request the reviewer hands over says so (`judgeEscalated`)
  * Rechecks conversation history and restored context before applying a background summary
  * When a skill you named cannot load, the agent now stops and asks instead of improvising
  * Hooks and MCP servers now receive `PROVENANCE_PROVIDER_SCOPE` when the app that launched the session set it
  * Allow one more attempt to clear old tool results after reopening a session whose required compaction failed
  * `muse serve` now closes the open approval of a subagent that has no session log of its own (for example one started by an earlier version) when a session that has not been compacted is resumed after a crash, so a late decision on it reports that it is already resolved instead of not found
  * A `/goal` replace question now appears even while a run waits for admission, instead of the submit being silently dropped
  * `muse serve` answers `plugin/install` and the `plugin/marketplace*` methods for an existing session it has not loaded with `sessionNotLoaded`, `sessionInUse` or `sessionAmbiguous` instead of `sessionNotFound`, so a client no longer treats a stored session as gone
  * After a compaction whose history clean-up was refused, the next model step no longer fails with "Origin read requires valid checkpoint-suffix ..."


  * While idle, `muse serve` no longer rewrites the lock file of every old empty session it has to keep, or re-reads most sessions it cannot list, every few seconds
  * Typing stays responsive in long sessions with many subagents
  * `muse serve` answers a `session/resume` that carries a known cursor by reading only the events after that cursor, instead of the whole session history. This includes a cursor taken from a streaming delta, which now resumes after the event it streams from. Such a resume of a session whose history exceeds the 64 MiB read limit now gets its new events instead of `noneReason: projectionReadLimit`


  * Pick the permission profile when resuming a served session with the `permissionProfile` member of `session/resume` (and the SDK resume option); an id the host does not offer is refused before anything is written
  * Muse now saves a note when cleanup after a finished turn keeps failing; an older Muse build cannot open a chat that contains this note, so update the app to open it (other chats are unaffected)
  * The Linux sandbox helper plants in-namespace loopback listeners for listed local ports and bridges them to host loopback (delivery half of `network.local_ports`; the profile verdict map itself lands with the agent side)
  * Session protocol now serves the model's narration between tool calls as `agentMessage` items, and every completed `agentMessage` says whether it is commentary or the final answer (`messagePhase`); the Python wire-types package has the matching typed field; view cursors saved by an earlier version are refused (`-32011` with reason `missingAnchor`; the resume guide covers the reopen)
  * `--preset empty` starts a session with no built-in tools; the model gets only the tools of MCP servers you configured
  * Apps connected to `muse serve` can follow a running subagent live by subscribing to its session, and unsubscribing from a subagent session no longer fails
  * Monitor feed lines are recorded as `monitorFeed` items; builds older than this change cannot open a chat containing one (updating fixes it)


  * `skill/list` rows include an optional `title` with the name a skill declares for people to read, beside the unchanged `displayName`
  * When a plugin hook finishes, helper processes it left running in the background are stopped so the plugin's installed files can be released; hooks configured in settings keep their existing background-helper behavior
  * `SessionStart` hooks report `clear` and `compact` as their source on the runtime's own `/clear` and compaction boundaries, so a hook that matches only `startup` no longer runs there
  * A permission-profile change made over the session protocol records the client's name on the durable audit fact and in the experimental `session/permissionProfileChanged` notification; a forked session's own fork entry carries no name until the child records a change of its own, and the fork is refused when the parent's retained history and live state disagree on the recorded name; an older Muse build cannot open a chat whose permission profile a newer build changed, so update the app to open it (other chats are unaffected)
  * Auto-review now hands an action to you for approval once the reviewer has used 15 steps without reaching a decision, instead of letting a single review run for dozens of steps and use many tokens


  * `muse serve` sessions started after the startup model list finishes loading, or after a login, use the sandbox the server checked at startup instead of checking it again for every session
  * Repeated status lines between commands no longer flood the transcript; the commands fold into one row
  * Resuming a session after its latest run was interrupted keeps the earlier title and history readable
  * Resuming a session keeps earlier run history readable after a later run replaces it
  * Paging through a large tool output in a `muse serve` client no longer re-reads the whole session for every later page while the session log is unchanged
  * Resuming a session again in the same `muse serve` process after its earlier load ended without a clean shutdown now reports the session as in use instead of risking a damaged session log
  * Forking a session with no turns yet no longer fails when background cleanup runs at the same moment
  * A question asked during goal-carried work without its own timeout now times out after 5 minutes (recorded as timed_out; no answer is chosen for you) instead of parking the run indefinitely; touching the prompt still cancels that safety deadline, and ordinary interactive questions keep waiting with no deadline
  * Claude plugins whose command files are up to 256 KiB now install
  * The verify reminder no longer pushes the agent past a question it asked you; it nudges only when the agent calls work done without running it
  * Sessions keep the selected model's output limit after model changes and reloads
  * Resuming a session keeps compaction usable after a later run takes over
  * Over `muse serve`, a session that lost saved records now opens with the rest of its history instead of failing with "projection unavailable"
  * The startup trust prompt no longer times out under terminals that report the cursor slowly, such as Zellij
  * Preserve measured context usage when resuming a session
  * After Muse restarts, a Workflow agent call whose saved start record is missing or incomplete, or whose agent definition is gone or no longer matches how the call started, now fails on its own with a result that says what happened and what to do next, instead of failing the whole Workflow
  * Running plugin hooks and MCP servers keep their original installed files available through completion and child cleanup when a newer plugin version is installed
  * Workflow subagents that pick their own model keep working when you resume a session with `--model` and later resume it without the flag (sessions resumed with `--model` on an earlier version are not repaired)
  * Startup notices for MCP servers the managed policy does not admit now appear even when a required MCP server fails to start
  * `sl` and `hg` commands that use globs or braces, such as `sl status *.rs`, now ask for approval like `git` commands do
  * Read-only Sapling commands such as `sl status`, `sl log` and `hg diff` are now treated like their `git` equivalents
  * Resuming a workflow after tbh stopped no longer fails the whole run when an agent call was still waiting for a free agent slot; that call now starts normally
  * `muse resume` no longer refuses a session whose journal head was pruned when a checkpoint anchors the suffix; the no-anchor case names the recovery
  * Sessions that `muse serve` recorded under the old `muse` provider label keep their reasoning after a model change and a restart, instead of dropping it or failing every turn once compacted
  * Resuming a workflow no longer requires repeating its name
  * Runtime-owned child runs (branches, side chats, subagents) no longer re-fire the root session's `SessionStart` hooks
  * Prompt hints and away recaps wait for a session's SessionStart hooks to finish before they run
  * Fix completed workflows reappearing as running after resuming a compacted session
  * Plan files under .agents/plans/ no longer raise an approval card — the directory is an ordinary writable workspace path, while the rest of .agents stays protected
  * When Muse resumes a Workflow after a restart and the script finishes without waiting for an agent call that Muse held back, Muse now tells you which call did not run, why, and what to do next, instead of reporting plain success
  * When a chat is stuck retrying a save that failed, `!` shell commands, `/compact` and new turns over `muse serve` now fail at once with the "saving failed … retrying automatically" message instead of a busy answer
  * `muse serve` now re-asks a pending approval with `approval/request` when a multi-stage approval moves on to its next stage, and when a client replays its `session/start` after a host restart, so session protocol clients see the prompt instead of a turn that waits forever
  * `muse exec` waits for context compaction to finish before exiting, so resumed sessions keep their compacted summary
  * On Windows, renaming a session now fails with a plain "not supported on this platform" error (`session/rename is not supported on this platform`) instead of an internal one, and a client that requests the new `sessionRename` capability at connect time learns that rename is unavailable there. `CapabilityName` gains a `SessionRename` variant; exhaustive matches on it need a new arm
  * A session whose MCP startup could not be audited (its open record was missing or unreadable) now shows one startup notice for each MCP server the managed policy did not admit, beside the audit-failed notice; a session whose every server was refused, which showed nothing before, now shows those notices too
  * `/goal` changes no longer freeze the TUI on long sessions; repeat Goal edits now re-read only newly committed run records instead of rescanning every run stream
  * Compacting a session keeps the request detail the summary needs, so manual compaction rebuilds the exact prefix instead of falling back to a bounded summary
  * Startup selection now skips a PATH-discovered system Bubblewrap copy that does not advertise every required capability and uses the embedded copy instead; an explicit override missing one fails closed naming the flag
  * Resending a request after a restart returns the original result instead of running it twice
  * With contributor mode ON, requests route to the family's `-contributor` model as soon as a fresh served catalog shows it — including mid-session logins, background refreshes, and late-appearing siblings — instead of sticking to the base model on a stale list
  * A session whose saved images or videos have wider folder or file permissions than the app creates now resumes, and its videos still send
  * `tbh serve -c` settings such as `endpoint_transport.base_url` now reach the model provider instead of being silently ignored
  * Opening the transcript link of a memory-only reminder helper, while its chat is open and the helper ran since the chat was opened, now says the helper kept no transcript and names its chat, instead of "session not found"
  * Explain context compaction failures in plain language
  * Over `muse serve`, retrying `turn/start` with the same command id but a different message or options while that turn is still parked (replacing a running turn, waiting for the running turn to finish, or waiting behind a reminder) now fails with `command_id_conflict` instead of being treated as the original turn
  * Sessions named more than once (an automatic name counts) open with their full history every time instead of sometimes showing an empty transcript
  * Keep `/side` and `/btw` progress visible while a side chat is starting
  * SessionStart hook runs no longer appear as `hookRun` items in the session view stream
  * Concurrent resumes of a `muse serve` session no longer run its SessionStart hooks twice
  * Turning off Contributor mode in settings now fully opts out, including background requests
  * Keep pending results from an earlier turn intact when the next model response is cut off
  * A compacted chat whose saved history file was damaged or deleted shows its full history again after the next resume instead of staying empty; a forked chat in that state now says why it cannot resume instead of opening with no history
  * The permission-profile refusal announced early in the 1.4.6 notes takes effect in this release: profiles the live session cannot enforce are now refused when chosen at launch (`--permission-profile` or the configured default) instead of silently collapsing to read-only; the refusal names each offending rule with the reason and a remedy (remove or adjust it, or set the temporary escape hatch to run with it unenforced and a warning). Profiles that keep a built-in profile's filesystem rules, `:unrestricted` included, keep working; profiles that add or change filesystem rules (deny rules included), add `workspace_roots`, or add Unix-socket rules are refused — most users can delete those rules and relaunch


  * Long sessions no longer spend more time on every frame keeping the session token totals up to date
  * Large batches of parallel tool calls now land their results without rescanning the transcript for each one
  * Bash command results no longer repeat the command back to the model, so a long inline script takes up context once instead of twice
  * Task panel refreshes stay fast in long sessions with many finished tasks
  * Opening a long older session for the first time now rebuilds its history many times faster


  * `muse serve` now tells session protocol apps on `initialize` whether this machine can enforce the shell sandbox and, when it cannot, why; the Python wire-types package has the matching typed fields
  * A skill can set `metadata.display-name` in its `SKILL.md`; the transcript's skill rows and the `/skills` list then show that name instead of the skill's id
  * Terminals that support program status reports (OSC 7501) can now show whether a session is working, waiting for you, or done
  * The agent can now generate and edit images when your model catalog includes an image model


  * `/goal cancel` and `/goal stop` now clear the goal like `/goal clear`, and `/goal` subcommands ignore case
  * `/goal <objective>` now asks before replacing an unfinished goal; Esc keeps the current goal and your typed text
  * Menus consistently use `⟩` to mark the focused choice


  * Resuming a session saved by an older version no longer sets aside one earlier turn's history on the next resume, including sessions an affected version already resumed
  * Manual /compact on a short conversation now summarizes the full history instead of installing an empty summary beside it
  * Stopping a subagent the agent is waiting on no longer makes the agent report the stopped result again in an extra turn
  * `session/list` now includes a session that another Muse Code process, such as an open TUI, is using; its details catch up as that session settles, and resuming it is still refused as in use
  * Long-running `muse serve` sessions no longer use a little more memory with every turn
  * A context compaction now always saves its resume checkpoint together with it; if the checkpoint cannot be written, the compaction is skipped and retried at the next step instead of leaving a session that resumes slowly
  * Clarify known turn errors while preserving sign-in guidance
  * Preserve pending tool results when a model rejects a large request
  * When a turn dies and its failure cannot be saved, a message sent after the quick retries run out (about 30 seconds) now returns a clear "saving failed: <cause>; retrying automatically" error instead of being silently held, and the chat unlocks by itself as soon as a retry (once a minute) saves the failure
  * When a tool panics with a text message while the turn waits on it, its failed result now includes that message (`tool task panicked: <message>`) instead of only `tool task panicked`
  * Forked conversations can continue after their first compaction
  * `muse serve` refuses a session whose permission profile needs the automated reviewer up front, with the reviewer-unavailable reason, when it starts without a saved model list and then falls back to logged-out mode, as it does on a logged-out start
  * After `/goal resume`, the agent can start workflows again when your settings allow them, instead of being refused
  * Forking a session whose earlier turns were folded into a summary, or one forked right after its rules were updated past a compaction, now gives a fork that every client can open
  * Closing stdin on a `muse serve --no-session-log` host while a turn is running now sends that turn's `turn/completed` (cancelled) before `session/closed`, instead of leaving the turn without a terminal
  * Retrying Stop while a workflow is recovering preserves its original acknowledgement
  * Workflow subagents that pick their own model now start in sessions launched with `--yolo` or with approvals off


  * Resuming a session no longer re-reads every finished agent, so sessions that ran many agents open much faster
  * Resuming or running a session with many workflow agents spends less time refreshing the workflow control room
  * Resuming a session whose workflows ran many agents starts its runtime much faster


  * Session protocol clients can install plugins and add, update, or remove marketplaces, with change notices after each success
  * `muse serve` runs its own reviewer, honors a configured `permissions.default_profile: ":auto-review"`, and a host with no default permission profile configured and no sandbox flags now starts new sessions on Auto-review instead of Ask me when a reviewer is available (a `--disable-sandbox` or `--sandbox-network` host keeps human approval; set `permissions.default_profile: ":ask-me"` to keep it everywhere)
  * A named toolset (`run.toolset`) can now select a server's MCP tools with a trailing `*`, such as `mcp__docs__*` for every `docs` tool or `mcp__docs__search*` for tools whose names start with `search`
  * `task/list` reports the session's running background tasks over the session protocol
  * Contributor mode is subscribers-only and routes each model family to its served contributor model; without an active subscription or a served contributor model the toggle stays hidden and requests go out unchanged
  * A `PostToolBatch` hook now runs once after each committed tool batch with the ordered tool calls; a handler can block the batch with a reason, stop the turn, or add context that is held until the turn's completion hook settles
  * A `StopFailure` hook now runs once when a turn ends in a final model failure and receives the failure category and safe details
  * Choose the permission profile for a served session at start with the `permissionProfile` member of `session/start`; an id the host does not offer is refused before the session exists, and a session served without a signed-in provider now lists the profiles the host policy excludes as unavailable, as a signed-in host does
  * Managed background shell launches under Linux proxy-only networking now carry a note that ports they bind are reachable only inside that launch, naming `--sandbox-network enabled` for serving the host
  * Apps using the session protocol can resume a paused workflow and replay the same receipt when retrying
  * Turn retry notifications now include the failing provider attempt's details (provider system, error kind, and HTTP status) for clients that read them
  * Approval prompts point to `/permissions` for changing approval defaults
  * Contributor mode is now on by default for subscribers, and after your first login inside the app the contributor-mode notice shows right away, before any request is sent in contributor mode; turn it off any time in `/settings`


  * The "Worked for" line shown after a long turn now ends with the date as well as the time, such as `Worked for 2m 29s · 9:34 AM · 8/Oct`
  * If you come back while a run is still going, the automatic recap now appears once that run finishes instead of being skipped
  * The host-network sandbox mode is now spelled `unrestricted` (`--sandbox-network unrestricted`, `network.mode: unrestricted`); `enabled` still works as a deprecated silent alias
  * The automatic recap shown when you come back now appears after 2 minutes away (was 3) and once the session has 2 of your messages (was 3)
  * `session/read` and `view/page` on a finished subagent's session now return its history instead of no history or a refusal
  * `PostToolBatch` hook feedback that ends a turn reaches the model on the next user turn, exactly once and in handler order
  * Pressing Esc before the model answers now gives back your message together with every message you queued after it, as one draft in the input box, images included, instead of returning only the newest queued message
  * Chat answers now favor diagrams drawn with text characters over raw Mermaid source
  * After an interruption, a Workflow task whose model and effort choice was never recorded is held with a reason instead of restarted, and recovery keeps the recorded effort even if settings changed
  * Agent definitions can choose a model and reasoning effort for delegated Workflow tasks
  * When `/goal` replaces an earlier goal, the agent is now told which goal was replaced, so it no longer mistakes the replacement for a cancellation


  * **Security:** Ask me and Auto-review now ask before running `find -delete`, `find -exec rm` (such as `find -exec rm '{}' \;`) or `find -exec '{}'`, as they already did for `find | xargs rm`, instead of running it without asking; `find -exec` with plain programs such as `grep` or `chmod` still runs, while some other launches such as `find -exec sudo rm -rf '{}' +` or `find -exec sh '{}' \;` now ask too; a `find -exec sh -c '…'` script can still run without asking, even one that deletes files
  * **Security:** Ask me and Auto-review now also ask before running a `find -exec` that reaches `rm` or the matched file through `sudo`, `env`, `setsid`, `nice`, `nohup`, `timeout`, `stdbuf`, `time`, `command` or `xargs` (for example `find -exec sudo rm '{}' \;`), instead of running it without asking, and before a `find -exec sudo` whose options it cannot read, even when the launched program is not `rm` (for example `find -exec sudo --bogus cat '{}' \;`); a known wrapper that launches a program such as `cat` (`find -exec sudo cat '{}' +`) still runs, and so does the matched file itself (`'{}'`) behind another wrapper such as `ionice` or `doas`
  * **Security:** Ask me and Auto-review now also ask before running a `find -exec` that launches `rm` behind a wrapper they do not otherwise know, such as `ionice`, `doas`, `flock` or `chrt` (for example `find -exec ionice rm '{}' \;`); `find -exec chmod`, `mv`, `sed -i` and `grep` still run without asking unless the command itself would ask (an argument named `rm` alone does not make them ask), and so does such a wrapper launching the matched file itself (`find -exec ionice '{}' \;`)
  * When another program replaces a session's lock file while Muse is running (for example a sync between machines), side chat and fork now explain what happened and that restarting the Muse process holding the session fixes it (the message names it), instead of a cryptic lock error
  * Sessions with an active `/goal` now save their resume checkpoint at compaction instead of losing it to goal usage tracking, including after the goal is paused, resumed, or replaced. If goal usage truly cannot be recorded, that compaction skips its checkpoint with the reason in the session log, and the next compaction tries again
  * Subagent rows, queued counts, and child views now stay in sync when the experimental TUI client is on — foreign assistant turns no longer stamp the live answer, sent input feeds the same queue the counts read, and resumed sessions reseed their child threads
  * Keep an image tied to its original message when background compaction drops a video that could not be sent with it
  * `/plan` on a small change now returns a plan instead of making the edit
  * Resuming a long session no longer marks an already-finished turn as cancelled, and the session keeps saving resume checkpoints afterward instead of replaying ever more history
  * When compaction cannot safely keep part of a conversation, such as a video, it now reports a normal compaction failure that tells you to start a new session with `/new` or `/clear` instead of an internal error
  * Keep an image tied to its original message when older tool output carried over from earlier turns is cleared from context
  * A logged-out `muse serve` host now gives new sessions your configured permission profile and sandbox flags instead of silently starting them as Ask me; an Auto-review profile is refused with the reviewer-unavailable reason
  * A skill already read in an earlier run of the same session is no longer reminded again in the next run; the reminder observer and admission now honor prior-run reads
  * The published session protocol schema now accepts the `null` the host already sends for `session/goalChanged.goal`, `session/branchChanged.branch`, `session/modelChanged.providerId`, `session/modelRouteUnserved.providerId`, `session/tokenUsage.modelId` and a failed skill import's `id`, so clients that validate host messages against it no longer reject them; in the generated TypeScript and Python types these members are now required and may be `null`
  * Messages sent during a reply still run after `/goal pause` or `/goal clear`
  * Stop automatic continuation when a reminder is rejected, snoozed or fails without fresh guidance
  * Resuming a session with a very large saved snapshot now reports the snapshot size when it cannot be read
  * After a rewind or a return from `/side`, a finished subagent hidden from the current subagent tree view no longer reappears when its workspace cleanup is reported
  * Permission profiles with filesystem rules the session cannot enforce (extra file or home-directory paths, workspace subrules, deny patterns, altered temp or root accesses, missing minimal read set, added workspace roots, or socket rules) are now refused at selection with the reason, instead of silently running read-only; setting `MUSE_PERMISSION_PROFILE_FAIL_OPEN=1` restores the old read-only fallback with a startup warning
  * Limit retries when saving a Monitor's final state and report when it cannot be confirmed
  * In containers where the sandbox cannot start, trusted workspaces can create session and subagent worktrees again, and untrusted workspaces get a clear refusal instead of a Git error
  * A network request that arrives while an identical request from the same tool call is already waiting for your answer now joins that prompt instead of opening a second one and running a second Auto-review; a different command in the same run keeps its own prompt
  * Long sessions that get a scheduled or background notification at almost every step now resume quickly from their latest compaction instead of rereading most of the session log
  * Queued /goal edits now deliver in the order they were accepted even when the system clock moves backward between them, instead of replaying newest-first
  * A workflow launch that was cancelled before it started is now recorded as cancelled; a saved session whose history leaves such a launch in doubt refuses to open with an error naming the launch instead of guessing, and a session whose cancel hit a storage error part-way reopens and finishes that bookkeeping instead of refusing to open
  * When picking up a handed-over or resumed plan, the agent re-checks the plan's next step against evidence that arrived after the plan was approved before starting long work on it
  * Clear leftover spaces when loading and indexing messages disappear from the session picker
  * The published session protocol schema now accepts the `null` the host sends for a root session's `sideFrom` and an unnamed session's snapshot `name`; both stay optional in the generated TypeScript and Python types
  * Closing the terminal while a hook is still running now stops the hook and the processes it started, instead of leaving them running after Muse Code exits
  * Continue unfinished work after a failed goal check only when usable guidance remains
  * Stopping or backgrounding a task that already finished before the session was reopened now gets the already-finished answer instead of `invalid_target`
  * TUI /export falls back to the OS temp dir when the target directory is unwritable, and transcript failures name the intended file
  * Starting with no model configured and a cold model cache now resolves the default model from the freshly fetched catalog instead of stopping with a missing-default error
  * A renamed session now updates in an open session picker right away
  * When a turn fails while draining hook continuations after a `PostToolBatch` commit and the first write of its `Failed` terminal does not land, the run is now closed with exactly one durable `Failed` terminal instead of being left open
  * After a rewind or a return from `/side`, a finished subagent hidden from the current subagent tree view no longer reappears when a new subagent with the same role starts or a late message to it is settled
  * Clearing a goal whose store cannot be read now reports the store as unavailable instead of claiming no goal is set
  * Escape returns directly to the composer from a workflow opened below it
  * Resumed older sessions and subagents now save a resume point at every compaction, and sessions holding an older-format resume point reopen without rereading the whole log
  * If Muse cannot read a chat's session log when the chat starts, the chat now fails to open with an error that names the failed read, and reopening retries it. Before, the chat opened but /new, /clear, /resume, fork and rewind failed until Muse restarted, and the next resume wrongly reported that the previous run had ended abnormally
  * When a disk fault left a live permission-profile change half-written, Muse could fall back to the old permissions even though the change might already be saved. Muse now finishes the interrupted write first: the change completes normally when that works, and otherwise the session stops accepting permission changes instead of falling back to the old permissions
  * `-c session_retention_days=N` sets retention for one run
  * Approval prompts open at the first choice instead of inheriting a previous Abort highlight
  * Session lists no longer fail after an interrupted update
  * File tools accept relative paths with `..` that resolve inside an allowed workspace root instead of refusing them
  * Improve context compaction timing across turns and after clearing old tool results
  * The file-tool watchdog row no longer promises "Esc to cancel" while an async question owns Esc; the hint hides until the question editor closes
  * Stopping a background task on the first reopen after the app closed unexpectedly now gets the already-finished answer instead of `invalid_target`
  * `web_fetch` now honors a live Unrestricted permission profile on every fetch — fresh, switched, and resumed sessions skip the per-host approval like `--yolo` — and reads profile static network targets before session rules, matching the shell order
  * Editing or pausing a goal no longer resets its progress-reminder timing
  * `muse serve` now prints a line naming any session whose saved view could not be brought up to date at shutdown, instead of exiting with no sign of it
  * Under `muse serve`, a running or finished subagent or workflow child's conversation is now readable over `session/read` and `view/page` from any client
  * Monitor watches over the new session connection now show their end marker (`Monitor "name" — ended` / `— failed` with the reason) and resume without doubling rows
  * Changing a `muse serve` session's permission profile while it runs now keeps the approval mode the client selected
  * Session lists stay available after an interrupted upgrade
  * Transcript rows left in-progress when a turn ends now settle as failed instead of hanging
  * Final answers report only the quantities asked for; extra accounting goes to a linked file instead of the chat answer
  * A workflow child that the model provider rejected as rate limited, overloaded or with a server error now reports that as its error kind
  * Opening `/permissions` immediately after session start no longer fails with "Session permission state is incomplete."; the picker waits for permission state to load
  * Gate-on `/new` and `/clear` no longer stall ~30s on sessions that start no MCP servers; the fresh-session handoff settles as soon as the host reports no startup task instead of waiting out the full settle bound
  * `muse serve` answers the app right away on a machine with no saved model list, instead of waiting for the model list download; the model picker and new sessions wait for the list
  * A session whose Workflow launch was cancelled before its owner bound it now shows the same "history unreadable" state whether it is read from the session cache or loaded in full
  * Resumed workflows keep their recorded names
  * A `Notification` hook no longer freezes the session while an always-allow rule is being saved to a stalled disk; the approval reports the save timeout instead


  * `muse serve` answers `initialize` without first scanning every retained session
  * Resuming a session whose workflows ran hundreds of agents spends far less time rebuilding the workflow view


  * Turn on Automatic session naming in `/settings` to have each session named with a short Name and a Description; a name you set with `/name` or `/rename` always wins


  * A turn that stops because the session's MCP link could not be confirmed now reports its own `mcpLinkError` turn error kind instead of a generic configuration error
  * Apps and SDKs can switch a session to a model id that is not in the model list, on the same provider, as `--model` already allows at launch; a mistyped id is no longer refused at switch time and fails on the next turn instead
  * When a resumed session can't replay its earlier private reasoning to the current model, the error now tells you to start a new session to continue and confirms the session's history is kept
  * Session-protocol clients can import foreign skills over `skill/import` — bring Claude or Codex skills into the user collection (or preview the run with a dry run) through the same shared pipeline the app uses, with installed, quarantined, skipped, and failed sets in the receipt
  * `/model <model-id>` switches to that model directly, without the picker; an id that is not in the model list applies to this session only and is not saved
  * `muse serve` now keeps up to 256 sessions loaded at once instead of 32, raises its own open-file limit at startup to hold them, and when the system's open-file limit still cannot hold another session it refuses that load with a message naming the limit instead of failing mid-load
  * Claude plugins whose hooks name events Muse does not run (such as `TaskCompleted` or `TeammateIdle`) now install; each such hook is skipped with a warning that names the event, and the plugin's other hooks, skills, and commands work
  * A workflow's row on the main screen now shows the workflow page's colored progress bar before its agent count
  * With Automatic session naming on, the bottom status row and `/status` show the generated short Name; `/status` keeps the session name that `/resume` uses in parentheses


  * **Security:** Static target matching now resolves hex, octal, and shorthand IPv4 spellings the way the proxy does, so wildcard allows can no longer admit a non-public destination through an alternate spelling; IP rules must use canonical strict literals, and anything else falls through to a prompt
  * **Security:** The `write_file` near-duplicate note no longer names a credential file, such as `.netrc`, that sits next to the file you created
  * Keep images tied to their original message after background context compaction
  * A brief server error no longer ends a chat right away when its model isn't in your model list; the request is retried again
  * Sessions holding an older checkpoint above a newer capable one now reopen instead of failing every resume
  * Monitor start guidance now names the sanctioned wait — end the turn when nothing else needs doing, because event batches wake the session — so a model watching a quiet job no longer fills the wait with sleep runs, log polling, or invented placeholder tool calls
  * Keep images sent in later turns tied to their original message after periodic context saves
  * When creating an operating-system socket fails with EPERM (for example crashpad's `socketpair` under a headless browser), the failure now carries guidance that names the sandbox as a possible cause with a probe to verify attribution, instead of no guidance
  * Restore complete bulk stop notifications when reopening a session
  * Background context compaction works after resuming a session, and your next message is no longer rejected when a background compaction cannot be applied
  * Queued messages left behind after a turn ends no longer get stuck — press ↑ at idle to pull them back into the composer, then edit and send them or clear them
  * Keep subagent answers visible after the parent reads their result
  * Forking a session that was rewound in an older version, or whose compacted history ends with a summary note, now gives a fork that every client can open
  * Keep an image tied to its original message when compaction during a turn or `/compact` removes a video sent in that same message
  * Sandboxed Linux commands no longer fail with "Argument list too long" when the inherited environment is large; the environment and profile now travel to the sandbox helper as staged files instead of command-line arguments
  * Hosts allowed in a permission profile now load from the sandboxed shell through the per-launch proxy instead of failing DNS resolution, and statically denied hosts fail without prompting
  * A long-running background command (a watch loop or dev server) no longer keeps your next message waiting behind log cleanup
  * Headless browsers (chrome-headless-shell, Firefox) and other tools that open anonymous AF_UNIX SOCK_SEQPACKET socketpairs now run in the managed Linux sandbox under Restricted and ProxyOnly network modes; re-addressable datagram pairs stay denied (full-Chrome headless still cannot take its ProcessSingleton lock under the filter)
  * The TypeScript SDK no longer asks `onApproval` again about a multi-stage approval the host already closed, when the closing decision's reply and the final stage update arrive together
  * The Python SDK no longer opens a console window on Windows when it starts `muse serve` from an app without its own console, such as a GUI app or a service
  * A chat that used a plugin recording session events is no longer refused after you switch it to another provider's model and resume it in an app
  * Shell writes to /dev/shm now persist for the rest of the session instead of silently vanishing after each command, and other writes directly under /dev now fail visibly
  * Every `-32030` `commandRejected` with reason `runtime_busy` now reports `retryable: true`, including the ones that reported `false` before (a `turn/start` or `turn/steer` refused while another session's turn is running, `session/rename`, `session/userShell`, workflow pause, cancel and child control); retry after a short wait, and switch to a fresh `commandId` if the same one keeps returning `runtime_busy`
  * `muse resume` refusal for a sequence-holed retained session names the expected and found gap positions
  * A session you started with an explicit approval mode and then left without sending a message is now cleaned up like any other empty session, instead of staying in your session list with no turns
  * When context compaction can't confirm where an older image came from, it now leaves a short note in the image's place and keeps going instead of stopping the run; the image stays in the session history
  * A temporary (not logged) session, or a resumed session from before permission profiles were recorded, no longer reports a read-only permission profile that nothing enforced; it reports the profile it actually enforces, or no profile when none is in effect
  * Stopping or backgrounding a task from an older session now gets the normal answer (finished, accepted, or not found) instead of an invalid-parameters error
  * Under `muse serve`, subagent and workflow child records now land in each child's own session log instead of mixing into the parent's log, for new and resumed sessions; older sessions with mixed-in child records keep working with no changes
  * A session whose transcript view fell behind a later compaction loads fully again instead of showing "live updates are unavailable" on every restart
  * The verify reminder no longer pushes a full app rebuild or a platform download when you run the build yourself
  * Answers to questions in chat fit on one screen again instead of running to a report; a request for a report, an audit, an inventory, or a file keeps the full detail


  * MCP server `url` and header values in `settings.json` and a trusted project `.mcp.json` now expand `${VAR}` and `${VAR:-default}` from your environment, so a checked-in config can keep its secrets out (write `$$` for a literal `$`)
  * Session protocol toolCall items now carry the task's latest status detail (status line, phase, progress, step, retry attempt, health, child counts); the Python wire-types package has the matching typed fields
  * Set `session_retention_days` in your settings file to delete saved sessions you have not opened for that many days; unset keeps sessions forever (macOS and Linux only for now)
  * Session protocol workflow items now carry monitor detail (launch token budget, declared phase, final summary, stop availability, child prompt references); the Python wire-types package has the matching typed fields
  * Shell commands, background monitors and hook commands now see the top-level chat's session ID in `MUSE_SESSION_ID` and the running chat or subagent's session ID in `MUSE_THREAD_ID`
  * `muse exec`, the interactive TUI, and `muse serve` accept repeatable `-c key=value` (`--config`) flags that set any existing setting for that run only, including MCP servers; secret fields take `${VAR}` references instead of inline values and managed policy still wins
  * Apps using the session protocol can pause a running workflow and read its paused state on the workflow item
  * Apps using the session protocol can upload video in chunks and attach it to a turn by reference
  * `muse serve` now pushes an experimental `session/permissionProfileChanged` notification when a session's permission profile is set or refreshed after start — from the picker, a resume selection, or a managed refresh — with the profile id now in effect (`null` for a launch-override profile) and, when a client command caused it, that command's id
  * Attached videos now send with your turn instead of being refused


  * The goal reminder is on by default again for every model except Muse Spark 1.3 at `max` effort, including models released later, because a long-task benchmark solved more tasks with it on. The todo and memory reminders keep their current defaults, and a saved on or off choice still wins
  * Clearing the input with Ctrl+C now says so, and when the Up arrow can bring the text back it says that too
  * Pressing Esc with text in the input box now shows that Ctrl+C clears it, and `/help` and the `?` shortcuts list Ctrl+C as clear, interrupt, or exit
  * Background updates can wake a conversation while a subagent is waiting for approval
  * The goal check now runs by default on new models and treats a requested publish as done only after the publish itself succeeds, so the agent keeps working instead of reporting done after a failed publish
  * When the agent rewrites its plan and drops unfinished steps, the plan panel now says how many were replaced
  * Quitting waits up to 5 seconds for a clean shutdown instead of 2, shows what it is waiting on when the exit is slow, and names that step if it still times out
  * The `grill` skill now explains decisions in your language and uses comparison tables when they help
  * `tbh exec` accepts inline `--flag=value` options
  * `tbh exec` rejects a repeated single-value option instead of silently keeping the last value
  * The macOS release for Apple silicon now requires macOS 12 or later
  * Long model-prefill waits no longer false-timeout while bytes are still arriving: the pre-content wait now treats transport bytes as liveness (300s silence budget, 1800s overall cap), and a fully silent first attempt gets exactly one escalated retry before the turn fails
  * Inside tmux, web links show only their clickable label when tmux is set to pass hyperlinks through to every attached terminal (for example `set -as terminal-features ',xterm-ghostty:hyperlinks'`); otherwise the address stays visible
  * A running interactive session now refreshes its remote feature settings every four hours instead of only at startup, using the same opt-out as the startup check
  * `--effort` now works as a shorter alias for `--reasoning-effort`, both when launching and in `exec`
  * The background command view now shows the whole command over several lines instead of one cut-off line, and it and the monitor view color the command as shell syntax
  * The grill skill's scope contract now treats a repository's own definition of done as its floor: the boundary cannot exclude what it requires, the "Done means" checklist cannot omit it, and adding it is not scope widening
  * Session-protocol clients can change skill activation over `skill/setActivation` — turn any skill on or off in user, project, bundled, or plugin scope through the same shared service the app uses, with the previous value echoed in the reply
  * Answers about what a skill runs now name the actual final program in plain words instead of stopping at the entry command
  * `muse resume <id-or-name>` on a session whose saved log can't be replayed now starts a new session that reads that log and continues the work, instead of exiting with an error
  * With `--disable-sandbox`, file tools can read and write outside the workspace whether or not the workspace is trusted and whichever built-in permission profile is selected, unless an administrator has turned off user sandbox overrides; `--trust-workspace` now only decides whether the workspace's skills and rules load


  * **Security:** File tools now refuse to read, search, or change credential files (SSH, AWS and GPG keys, keychains, saved browser logins, Git and GitHub CLI credentials) and anything inside the Trash, even through links; the match is by file and folder name, so project files with these names are refused too, and the shell is unaffected
  * **Security:** Ask me and Auto-review now ask before running dangerous commands hidden behind wrappers such as `env LD_PRELOAD=…`, `nice`, `timeout`, `xargs`, or a wrapped `bash -lc` script, matching the unwrapped commands; benign wrapped commands like `timeout 5 cargo test` still run without asking. A shell invocation that is not a `-c`/`-lc` script (for example `bash ./run.sh` or `bash -cl '…'`) also asks instead of auto-running
  * **Security:** Creating a session worktree in an untrusted Sapling repository is now refused with a clear message instead of running that repository's hooks
  * **Security:** Shell approvals now deny the whole action when a deny rule is added during review, including session approvals and approvals whose rule save failed
  * Long sessions let go of finished task data, so memory grows more slowly over many turns
  * Stopping a background shell now also ends child processes that moved into their own process group (such as `timeout`-wrapped commands) instead of leaving them running after the stop reports cancelled
  * Keep readable agent paths in subagent message cards
  * Tool calls denied before running, or naming an unknown tool, now show as rejected or failed items with their result text in every session view instead of silently disappearing
  * Scheduled task confirmations no longer promise incorrect repeat intervals
  * `--worktree` sessions start correctly in sandboxed Git repositories
  * Preserve hook blocks when the same output requests approval or rewrites tool input
  * Paused goals stay paused when the assistant reports a blocker
  * Terminal commands that cannot start now report the real reason instead of running in the background
  * A turn no longer ends with an event-log error when a background command finishes after the conversation was compacted
  * Keep plugin command approvals revoked after rejected input during startup
  * Identify hook matchers whose regex is too big to compile
  * `/status` shows context usage after a turn instead of sticking at not projected
  * Resume sessions correctly when a policy rule denies a compound shell command after its final approval
  * An unreadable `settings.json` or `trust.json` now prints one warning naming the file and the error, instead of silently running as if the file were missing
  * Linux sandbox preserves explicit write access when a read grant names the same path
  * Recover saved command approvals after repeated restarts
  * A protected file write still waiting for your review when the session restarts now reopens under the same approval instead of being cancelled, so you can decide it without asking for the write again
  * The `/` command palette shows one row for identical copies of a skill kept in several folders, such as `~/.agents`, `~/.claude` and `~/.codex`, instead of one row per copy
  * Subagent approval requests remain available when the parent conversation starts another turn
  * Keep background Bash commands recognizable after a session restart
  * Stopped or closed subagents report their final status correctly
  * Long-running sessions resumed after an upgrade no longer become impossible to resume again after their next compaction
  * Keep nested subagent starts and completions in their parent conversation
  * Recent messages and detailed results no longer run together while a tool is still running
  * Text copied from the conversation no longer carries trailing spaces padding each line to the terminal width
  * Long sessions release covered in-memory session mirrors as checkpoints land, so memory grows more slowly over many turns — saved history is unchanged
  * A queued item delivered by a later run is no longer delivered a second time after a restart when a context checkpoint on the delivering run had pruned its delivery record
  * `tbh -w` creates a session worktree again on macOS instead of failing with Operation not permitted
  * Changing the model while a turn is running now updates the approval reviewer instead of leaving it on the previous model
  * Pressing Enter right after answering a permission prompt no longer sends the half-typed message hidden behind it, and a prompt that just appeared ignores Enter, y, p, and number keys for a moment so a stray keystroke can't approve it
  * Sessions served over `muse serve` now load your custom agents just like the interactive app, instead of offering only the built-in agents
  * A resumed session whose profile the enterprise config refloor downgraded to human no longer fails startup when the approval reviewer cannot be built
  * A running session keeps its Linux sandbox when an update replaces its executable before the first sandboxed command, instead of failing to start
  * Quitting while an agent or workflow child is still being admitted no longer stalls shutdown for its whole timeout and ends the session cleanly
  * A Workflow tool call given an object argument now receives the object itself instead of a JSON-encoded string
  * Restore readable `/loop 2d` schedule confirmations that explain the monthly restart
  * Resumed sessions no longer show finished or cancelled subagent rows
  * Background workflows can start after restarting a session without waiting for a new message
  * Generated images now save in workspaces on EdenFS or NFS instead of failing with "write failed"
  * A hook that already finished keeps its real outcome instead of showing cancelled when the run ends at the same moment
  * Keep reported token usage when a background context summary fails
  * Enter in `/resume` and `muse resume` no longer opens a different session when the one you moved to drops out of the list while it refreshes; pick again instead
  * `tbh exec` rejects an empty `--worktree-existing` instead of silently using the current directory
  * Prevent scheduled work from running twice after a storage retry, clock rollback, and session resume
  * Fix waits that remain blocked after a nested subagent stops
  * Workflow steps can read full results from earlier steps
  * Starting or resuming a session through the SDKs no longer drops the events delivered together with the reply
  * `view/page` now refuses a child session, or a session that loaded with no live view, instead of slowly rebuilding its whole history; `session/read` still returns such a session without its history, and in Zed a session that loaded with no live view opens with an empty transcript
  * The terminal no longer flashes every second while a workflow runs after its progress block has scrolled into history
  * `MuseClient.spawn` in the Python SDK now raises `MuseHostStartError`, carrying the host's exit code, the last lines of its stderr, and whether the host had already answered the startup handshake, instead of a bare `ProtocolError` (`connection reached EOF`)
  * In Vim mode, a counted search repeat such as `999999n` no longer freezes the composer on a long draft
  * In Vim mode, a search no longer matches inside an emoji or accented letter, so `d/`, `c/`, and `y/` never cut a character in half
  * Python SDK `on_approval` is asked again when a multi-stage approval moves to its next stage, instead of leaving the turn waiting
  * Native subagent results retry cleanly after a temporary session storage failure
  * `view/page` again serves a child session, or a session that loaded with no live view, when an earlier build saved its view, so Zed shows that transcript instead of an empty one
  * Long turns that finish on their final step now show the final answer instead of an error
  * A long-running session resumed above a capable checkpoint floor no longer stops pruning when checkpoint capture is refused; the floor's authority is carried forward into a new prunable checkpoint so the log stays bounded and the session still reopens
  * The TypeScript SDK no longer applies events twice when a second gap notice arrives while it is still filling the first
  * Sessions with MCP servers keep accepting new turns after their context is compacted
  * Long answers no longer wrap a line between inline code or a link and the punctuation right after it
  * After resuming a session, the background-command reminder reports the real time since the command last printed output
  * The Python SDK no longer applies events twice when a second gap notice arrives while it is still filling the first
  * Re-checking a finished background command no longer adds another "Finished" row — repeat polls of an already-reported result stay quiet while still returning the full output
  * Show a background subagent's paused, resumed, or redirected state in work status instead of its earlier state
  * `MuseClient.spawn` in the TypeScript SDK now says why the host could not start — the missing binary, or its exit code and the last lines of its stderr — instead of a bare `write EPIPE`
  * `MuseClient.spawn` in the TypeScript SDK reports the real reason when `muse` answers the startup handshake with a reply the SDK cannot use, such as a version mismatch, and says when the host died after answering rather than at startup
  * Sessions left behind by an unfinished `/delete` show up in the session list again
  * Background command completion notices that run out of room now say how much of the output is shown and where the full output is saved, instead of silently cutting the end
  * Keep images from earlier turns tied to their original message after periodic context saves
  * Workflow tasks can continue running commands after background results wake them
  * `muse serve` argument errors now use the same wording as the rest of the CLI, repeated `--provider`/`--model`/`--sandbox-network` flags are rejected instead of silently taking the last value, and the attached `-c<key=value>` spelling is accepted
  * `/clear` and `/new` keep the prepared session available while switching sessions
  * Subagent capacity rejections now say to raise `agents.execution_capacity` in user settings and start a new session
  * Restarted sessions stop waiting for message receipts when tracking could not start
  * In-app `/resume` keeps showing "Indexing sessions…" after it loads more rows, until indexing actually finishes
  * Restore background work status when reopening a conversation
  * Resumed sessions keep older background work from replacing newer conversation state
  * Interrupting a request_user_input card before answering any question now reports no consent in the tool result, so the model stops or waits instead of proceeding with the recommended options
  * Checkpoint-covered session mirrors of run starts and user inputs now count against their retention tail, so long sessions stop accumulating them for the process lifetime
  * Turning off web fetch in `/settings` no longer also stops the model from checking on background work
  * Forking a session now works after a long turn was compacted and then received more of your messages before it finished
  * Switching a session to the Auto-review profile is refused when no reviewer can be prepared, instead of committing a profile that cannot run
  * Linux sandbox errors now name the rejected helper or Bubblewrap binary and the setup change that fixes it
  * Python multiprocessing pools now run inside the macOS managed shell sandbox instead of failing with PermissionError at SemLock
  * On a short terminal, a multi-step command approval now keeps showing which step is up and that step's command (cut with … when it is too long), with every choice still visible
  * A background child that moved into its own process group (for example under coreutils `timeout`) no longer survives process shutdown or fixed-child cleanup — the exit sweep and the web-fetch child settle now check the leader's whole session before deciding nothing is left to kill
  * Subagent worktree creation over serve on hosts without an enforceable creation sandbox now succeeds for trusted workspaces instead of refusing; untrusted workspaces still refuse with the trust-or-sandboxing remedy
  * Sessions with MCP servers keep accepting new turns after a later turn compacts the conversation, and a failed MCP link is reported as such instead of as an MCP startup audit failure
  * Long mirror sessions no longer stop publishing compaction checkpoints after a few dozen turns: the preserved recent suffix is now capped against the hard context limit instead of growing with the whole history, so each replacement stays small enough to install
  * Effort picker and settings cycle offer only the reasoning levels the active model supports
  * A chat whose model is no longer offered now stops right away with a message listing the models you can switch to, instead of retrying for several minutes and ending in an internal server error
  * Compacting a session that was started in the terminal app and later reopened through `muse serve` no longer fails as if the conversation had changed
  * Approval cards on short panes fit the command to the panel so every choice stays visible
  * After `/compact`, the compaction now shows as finished only once its own cleanup is done, so a message sent right after "Compacted" is no longer refused as busy by the compaction
  * File edits inside a `--worktree` session worktree no longer ask for approval every time — Auto-review now handles them like edits in the main checkout, while the worktree's own `.git`, `.muse`, `.agents` and `.husky` metadata still needs your approval


  * `muse resume` lists the sessions Muse has already indexed right away, while it checks the rest in the background
  * Long sessions stay responsive as background activity rows arrive, even with many earlier prompts in the session
  * With no session index, or one missing many sessions, `muse resume` now lists your newest sessions while it indexes the rest instead of waiting for all of them
  * Checking on a session that is not open no longer re-reads its whole saved transcript when nothing has changed since the last check
  * Faster startup when a cached model list is available
  * With no session index, in-app `/resume` now indexes several sessions at once, so the full list finishes sooner
  * Cancelling a command with a large process tree is faster on busy machines because teardown now scans the process table once instead of once per process in the tree
  * Session retention cleanup does less background work when many saved sessions are old
  * `muse serve` no longer takes tens of seconds to start answering when many sessions are saved
  * Long in-progress sessions stay responsive; transcript trimming no longer rescans history beyond its size caps on every frame
  * Long tool-heavy sessions stay responsive instead of repeatedly re-parsing earlier tool output


  * Session protocol `reminderChild` items carry `blocking: true` when the reminder holds the turn open, so apps can say which reminder the turn is waiting on
  * Plugin management is on by default — browse, install, and create plugins from `/plugins`, `muse plugins`, or the Settings Plugins row with no setup
  * Each image on a message now carries a stable id apps can use to refer to it
  * Set `ca_bundle` to your company's CA file and model providers plus telemetry trust it, so corporate networks that inspect traffic connect instead of failing; certificate problems now report a clear error instead of retrying
  * Workflow items served by `muse serve` now report the run's real duration and, for each child that failed, its failure kind and reason
  * Session protocol clients can read the hook and plugin catalogs over `hook/list` and `plugin/list`
  * A reopened session can show that its last turn failed: `session/resume` and `session/read` now return how the last turn ended, with its error, as `lastTurn`
  * Session protocol clients can track hook runs in the session view as hookRun items
  * `/resume <id-or-name>` inside Muse Code switches straight to that session, like `muse resume <id-or-name>`
  * `muse exec --disable-reminders` runs without reminder agents
  * Session protocol serves `turn/foregroundCompleted` when the answer is done but background reminder checks still hold the turn open, so apps can stop showing "Working…" while the checks run


  * Queued input uses a shared tree with agent names and delivery hints
  * When the agent pauses its automatic `/goal` follow-up turns, the goal progress row shows for how long, such as `snoozed 15m`
  * `muse exec` and offline sessions using Spark 1.3 contributor now default to max reasoning effort, like connected sessions
  * `muse exec` and offline sessions now include web fetch like connected sessions
  * Reasoning effort picks are now remembered per model, so switching models restores each model's own saved effort
  * `muse trace inspect --causal` shows which model request message contains an installed summary
  * Removed the `/delete` command
  * HTTPS clients trust your system's certificate store alongside the built-in roots, so corporate networks that inspect traffic connect without extra configuration
  * Live watches and realtime connections trust your system's certificate store and honor proxy settings, so corporate networks that inspect traffic connect without extra configuration
  * Clarify cumulative token usage and current context estimates in `/status`
  * Repeated scheduled-task fires from the same job now show as one summary row instead of one row per fire
  * `muse exec --disable-write` and `--disable-shell` no longer offer the disabled tools to the model
  * Sessions now report whether they are a top-level session or a subagent, which session a subagent belongs to, and which client opened them, so clients can tell them apart without guessing from folder names
  * Exit confirmation now defaults to Exit anyway so Enter confirms the exit
  * Rewind can again reach the earlier turns of a long session after its automatic history checkpoint, with the same history the branch would have had without the checkpoint
  * Ephemeral `muse serve --no-session-log` sessions can now change approval modes freely during a session (switching to or from "always allow" and the other approval modes is no longer locked to the mode the session started with); managed policy still applies
  * The queued-input panel now shows `↑ to edit` when pressing Up would pull your queued messages back into the composer
  * The session protocol no longer offers `session/delete`; a client that sends it gets a method-not-found error
  * `work_status` reports running and terminal states for background monitors and shows naturally completed native subagents as paused with a result ready
  * `muse serve` clients can steer a skill into a running turn by sending its skill part to `turn/start` with `ifBusy: "steer"`
  * While a turn is running, a skill typed or picked in the composer now steers into the turn with Enter or waits for the next turn with Alt+Enter, instead of being refused
  * While a turn is running, Tab now queues your message for the next turn and Alt+Enter inserts a new line, so Alt+Enter works the same in tmux whether or not a turn is running; with nothing to queue, Tab inserts a tab. If you set your own `composer.newline` keys, add `alt+enter` to keep it as a newline


  * **Security:** Worktree creation from untrusted sources runs sandboxed and refuses when no sandbox can protect it
  * Recover the latest hook-blocked prompt when new input arrives as a run finishes
  * Pressing Ctrl+C to clear a draft now also removes its pasted images and videos, so a new video can be pasted right away
  * Switching sessions with `/resume` no longer freezes on "Restoring conversation" until the next keypress
  * TypeScript SDK connections no longer retain every command payload in memory
  * TypeScript SDK no longer opens a console window when it starts on Windows
  * A pasted video whose upload stalls now times out and retries instead of hanging the turn
  * The terminal no longer flashes each time a running workflow reports progress
  * Workflow progress, completion, and save-as use recorded names and hide anonymous internal identifiers
  * The session list orders by latest activity, so reopening a session no longer moves it to the top
  * `/goal` works in a session that was interrupted before its first goal, instead of failing with a goal-store custody error
  * After you answer an approval, Esc and typing no longer reopen it and fail with "approval decision failed" while the prompt is still closing
  * Load ancestor project rules in Sapling repositories
  * Subagent nudges and close-outs keep working after a session resumes from a checkpoint
  * `muse resume` recovers sessions with very large saved snapshots
  * In `/resume`, rows you scrolled past stay in place when other sessions change; a note says when sessions changed above, and moving back to the top shows them
  * Accepting the workspace-trust prompt during `muse resume` no longer leaves a blank terminal — the startup progress row stays visible through the post-prompt load instead of going dark until the transcript appears
  * Model timeout error no longer blames your local network when the service does not respond
  * A rejected turn or steer replayed after a session resumes answers the recorded rejection instead of being re-judged, and a new turn can no longer start under a rejected command id
  * Sessions with a damaged view stay usable and report history as unavailable instead of failing with an internal error
  * Recover the latest hook-blocked prompt when older queued inputs share its text
  * A model request stuck on a failing server route now moves to a fresh route after three server errors instead of retrying the same route ten times
  * Max reasoning effort now shows for settings-listed models that declare it
  * Muse now starts when a project or home folder has a plain file named .agents, .codex, or .claude, skipping that skills location instead of exiting with "Not a directory"
  * After a restart, approving a re-presented ordinary approval now runs the tool exactly once instead of accepting but doing nothing; denying still never runs it
  * After a restart, a fresh protected review stays pending for a connected reviewer until they decide it instead of aborting before the first `approval/listPending`; a resume with truly no reviewer still aborts fail-closed
  * Resume recovers sessions that previously stopped with a permission recovery error
  * Preserve a forked session's checkpoint state after reopening
  * Ctrl+C and Ctrl+D in a side chat now return to the main chat instead of quitting the whole session, and the side status row says whether the key stops the running side turn or returns
  * A finished run no longer freezes the session while it tidies up its compaction summary in the background, so the command that ends the run stops timing out
  * Resuming a session no longer fails while background indexing reads it, and the already-open error no longer names a program that already exited
  * `muse serve` rejects a session start whose saved default profile needs an automated reviewer this host does not have with a clear `permission_profile_reviewer_unavailable` reason instead of an internal error
  * `/feedback` upload failures now show the server's reason instead of only the status code
  * After a resume falls back to a recovery checkpoint, earlier chat history stays visible instead of the conversation looking empty
  * A named toolset (`run.toolset`) can now select MCP tools by their full name, such as `mcp__docs__search`; if a selected MCP tool is still missing after the MCP servers start, the run stops before contacting the model and lists every missing name
  * The warning for a plugin blocked by changed cache files now names the changed or missing files and says to update or reinstall the plugin
  * `muse plugins approve <plugin-id>` succeeds for an installed plugin that has nothing to review
  * Sessions whose saved history view was written by an older build and could no longer be restored now rebuild it from the session log on resume, instead of showing history as unavailable on every load
  * Reopening a session that contains a record written by a newer version now shows the rest of its history instead of an empty conversation
  * Claude plugins with hooks that set `asyncRewake` or `once` now install, skipping just those hooks with a warning instead of refusing the whole plugin
  * A plugin whose cached files are missing or damaged no longer blocks installing or updating other plugins; Muse warns and names the `muse plugins update` command that repairs it
  * Reading a large image file no longer sends the model a copy several times bigger than the file
  * When a trusted project folder cannot be verified, the MCP startup error now names that folder and the reason instead of blaming a missing `.mcp.json` file
  * "Loaded skill" now appears only when a skill is actually loaded, not when its text just shows up in a message, a tool output, or another skill
  * Let large sessions carry pending results before compaction when the complete request fits the configured context budget. Manual compaction now explains when pending results need a completed model turn first
  * Claude plugins whose command files use capital letters, such as `reviewPullRequest.md`, now install, and each command runs by its exact name
  * Plugins that list other plugins they depend on now install instead of being refused, and `muse plugins validate` and `muse plugins install` show whether each of those plugins is installed and warn about the missing ones
  * `/name` explains why session naming is unavailable and how to recover
  * A settled approval in an open session now points at the same place in its history as the session's saved view, on any machine
  * A served session resume that your permission policy blocks now explains it was refused by permission policy and how to recover, instead of wrongly telling you to retry on a compatible host
  * Starting inside tmux no longer hangs before the first screen when a tmux query does not answer
  * Resuming a long session that keeps receiving subagent or background notifications now starts from its latest compaction instead of rereading the whole session log
  * The todo list above the prompt stays visible between runs while a scheduled task is still active, instead of disappearing after each run and reappearing at the next one
  * Resuming an empty session no longer shows a false crash warning
  * Reopened SDK sessions keep the Workflows setting and can run workflows; sessions restored from compaction or periodic checkpoints can also be renamed
  * Model failures now suggest checking service status and retrying
  * Side chat no longer refuses to start on compacted sessions
  * Staged work keeps a todo item for each named stage and checks it off when tool output proves that stage landed, so the visible plan no longer stays on a finished stage
  * `/exit` typed right after a Workflow launch now asks before quitting instead of exiting without the confirm and abandoning the run
  * Ephemeral `muse serve --no-session-log` sessions with a configured permission profile now honor approval-mode changes during the session (switching to "always allow" takes effect for the next action instead of still asking); on those configured ephemeral sessions a native auto-review child inheriting a managed prompt reservation is now refused like the session's own actions, while durable sessions and profile-less hosts keep their existing child behavior
  * `muse resume` no longer refuses a session after you pressed Esc on a turn that had just compacted; that Esc now stops the turn and keeps your message instead of putting it back in the composer
  * Opaque workflow child failures now report their specific error kind
  * A message sent while a background compaction is wrapping up now starts after it instead of being rejected with "the runtime is busy"
  * Keep the Sent marker visible when a session message's delivery is unconfirmed
  * Keep images available when compaction removes a video from the current turn
  * Preserve work-stop notices when a session is interrupted
  * Pasted text that arrives in split terminal reads collapses into one placeholder instead of stranding leading characters outside it
  * Feedback can now be sent with no session open
  * Plugin tools can show their own running and completed names. Image generation now shows Generating image and Generated image, while image editing shows Editing image and Edited image
  * Background message tasks stop polling for unsupported delivery receipts
  * Stopping your own background Bash task with `work_stop` now settles the transcript row to the task's real ending (for example `Stopping work — cancelled`) instead of leaving it as `unresolved — manual reconciliation required`
  * Reconnecting to an open session from a machine with different settings now replays its history with the same numbering as its saved view
  * Report the full wait in model failure summaries instead of starting the clock at the first failure
  * Let stopped subagents finish cleanup when cancellation is recorded by their parent
  * Zero-byte model responses now preserve the final attempt request ID
  * `/clear`, `/new`, and in-TUI `/resume` no longer crash with "old runtime did not stop within 2s" on slow machines — the new session appears right away while the old one finishes saving in the background, and you get one notice with the old session's resume command if that save does not finish cleanly


  * Shutting down many stdio MCP servers at once no longer stalls: they share one scan of the process table instead of each scanning every process on the machine
  * `/resume` lists saved sessions right away while the app indexes new ones in the background, instead of reading them all first
  * `/resume` in the default app lists sessions from one background indexer, newest first, as it writes them, instead of reading every session log again
  * `/resume --last` and `/resume <name>` no longer reread every saved session once Muse has indexed them in the background
  * Long sessions use less peak memory per model step: building the provider request now moves the message history instead of copying it, cutting the per-step spike that grew with history length


  * `/delete` asks before removing the current session and its child sessions; video-enabled sessions and sessions with unverified log ownership are kept with an explanation
  * Background Bash commands return a Work ID so agents can stop the command
  * Muse session protocol clients can grant several workspace roots at once — `session/start` and `turn/start` accept a `workspaceRoots` list of absolute paths; every listed root gets the same write access as the primary root, and a `turn/start` list replaces the set for that turn and later turns
  * Added `muse voice transcribe <file>`
  * Added `muse model-profile show <model> --effort <level>`, which prints what a model actually resolves to for each setting at that effort level
  * `session/list` accepts an optional `filter` that narrows the list by session ID, branch, or name and title words, and echoes the filter it applied as `appliedFilter`
  * The TUI serve lane honors several workspace roots at once — every listed root gets the same write access as the primary root, each extra root's own rules file loads under that root's recorded trust, and the system prompt names every root; extra roots never gain project trust
  * `muse serve` accepts feedback submitted by connected clients
  * Choose the provider and model for one `muse serve` process with `--provider` and `--model`, without changing saved settings


  * The `model/list` described-level schema type is now `ModelDescribedReasoningEffort`, and per-level `description` is omitted when the catalog declares none
  * Subagent-tree live rows now breathe color smoothly — the ◆/◈/◇ glyph brightens and dims smoothly instead of stepping through a few held shades, matching the resume startup row
  * A follow-up sent while your lane is still busy gets an immediate "Received, on it." instead of silence until the current step ends
  * Show alt(option) in tmux shortcut hints and explain Mac modifier names in shortcut help
  * Automatic history-preserving checkpoints every 16 MiB of session log are now off by default while their follow-up fixes land; set `context_compaction.periodic_checkpoint_bytes` to a positive byte count (for example 16777216) to opt back in, and compaction checkpoints are unaffected
  * Retry stalled model responses through the remaining attempt budget
  * Verify reminder no longer accepts a scoped "not run" disclosure as cancelling a done or fixed claim, lint alone as the covering gate when a test exercises the change, or "cannot run here" without a failed attempt to acquire the runtime or device (install, lease, launch)
  * Grill uses available project checks to focus follow-up questions
  * The full-screen monitor view shows the command or script the watch runs, with secret values masked
  * The rewind picker shows turns older than the live window as read-only history
  * Idle composer tips can now suggest using a workflow or asking the agent to monitor a long-running task
  * Compaction now shows `Compacting context` while running and `Context compacted` when done
  * While working on a `/goal`, the agent can pause its automatic follow-up turns for up to an hour while it waits on a background command or monitor, instead of checking again and again; the completion notice or your next message resumes the goal at once


  * **Security:** Subagent worktree git probes and cleanup dirty checks now run in the actor-confined sandbox, so hostile repo config in an agent-writable nested repo can no longer execute filter commands on the host. When the sandbox cannot be created, cleanup keeps the worktree for inspection instead of deleting it
  * Keep human messages that match generated summaries when replaying compacted conversations
  * Recover session name changes from saved checkpoints
  * Long sessions with a background monitor, running subagents or many open tool calls keep their live view history up to date instead of freezing
  * Keep previously completed Workflow indicators from reappearing when a session resumes
  * Ignore saved work-stop notices linked to a different session when resuming
  * Rejected peer messages no longer appear delivered or read
  * Completed message batches with invalid results show an unresolved status, consistent with message headers and groups
  * Lost task-stop confirmations no longer appear as a disconnected session
  * A subagent's final result stays visible in its detail view instead of briefly disappearing while the view refreshes
  * Unstarted subagents from older sessions without saved execution state are now marked failed after a restart instead of staying scheduled forever
  * Prompt Hint now sees the full conversation instead of only the last turn, Away Recap has its own session cache key, and side-call model requests carry a purpose label so they are no longer mistaken for the main conversation in session records
  * The verify reminder's checker now keeps its fixed `high` level only on the Muse Spark 1.3 models at `max` effort — the configuration that level was actually measured on. On any other model, a session at `max` now gets a checker at its own level instead. This mattered because `max` can be reached on models that do not offer it in the effort picker: a stored setting or an effort carried across a model switch all keep `max`, and those sessions were being checked with a level tuned for a different model
  * `muse exec` exits with the run's own result when post-run cleanup stops responding, instead of failing a completed run
  * Long reasoning turns are no longer cut off by the stream idle timeout while the model is still thinking
  * A finished subagent now shows above the agent's final reply in the live transcript, matching a resumed session
  * Restore recorded workflow completion and cancellation status when resuming a session
  * Stopping a watch shows one completion with its reason available in expanded details
  * Prevent `work_stop` from leaving the session waiting after a subagent's background tools stop
  * Keep repeated and queued messages distinct when continuing a conversation
  * Long sessions no longer fail every later turn with `Duplicate function_call_output` after an automatic context checkpoint
  * A session being deleted no longer appears in the session list while its removal is still in progress
  * Images read with `read_file` are re-encoded when over 2 MiB and requests keep image payload under a budget instead of failing with HTTP 413
  * `bash_input terminate` on a background command that carries a v2 Work ID now stops it (or returns its finished result) instead of failing with a Work Stop contract violation
  * Reopen saved sessions without losing their original checkpoint capture choice
  * Stop child agents consistently from tool requests and confirmed item or bulk actions
  * The `/model` flow no longer flashes the bottom status bar between the model and reasoning-effort pickers, and the reasoning-effort picker no longer repeats a hint line on the selected row
  * Keep restored workflow messages in their original conversation positions after session resume
  * Workflow stop receipts show cancellation after the workflow stops
  * A turn that includes a video input no longer fails with an invalid-checkpoint error when an automatic history-preserving checkpoint comes due; the checkpoint is skipped with a recorded reason and the previous one stays in place
  * Changing the Workflows setting between sessions is announced to the model on the next turn even when the session resumes through a checkpoint
  * `--model` now accepts the name shown in the /model picker and resolves it to that model's id instead of failing with "model does not exist or you lack access"
  * Detail lines under the Thinking and Working status now start their connector under the status diamond instead of under the status text
  * Sessions no longer become unresumable when a checkpoint grows past the resume reader's size limit; the oversized checkpoint is skipped and the previous one stays in use
  * Resuming saved sessions now restores missing conversation history
  * Pending approvals listed for a session that is not open now point at the same place in its history as the session's saved view, on any machine
  * Sessions no longer exit silently at startup on terminals that never answer the cursor-position query
  * Preserve saved subagent stop results when retrying older long request IDs
  * Peer messages that cannot start a turn now show as parked until your next turn in the queue instead of looking stuck
  * Messages and follow-up instructions sent on later turns reach the original running subagent
  * A finished background result no longer stays hidden behind a stuck "Working" indicator when a new prompt lands as the previous turn ends
  * Use Up or Ctrl-P to recall a hook-blocked prompt while preserving your current draft
  * Oversized tool-call identifiers return a retryable error without interrupting other tool calls
  * Keep credentials in macOS Keychain across updates
  * Installing a plugin from `/plugins` now finishes on the plugin's own page with an "Installed <plugin> plugin." note instead of an extra screen, and Discover marks installed plugins so Esc takes you back where you started
  * When a checkpoint cannot be saved, the turn keeps going from the previous checkpoint instead of failing with `invalid context projection checkpoint`; the refused checkpoint leaves nothing behind for a later read or resume to trip on
  * Starting a session with a chosen id no longer fails with an id conflict while the host is cleaning up an unused session directory for that id
  * A clean session end no longer fails on a slow disk while shutdown time remains; the final log flush now uses the whole shutdown window instead of a fixed ten seconds
  * Reject new managed-work batches above the session limit while preserving existing work status and controls
  * The monitor view's command line keeps the rest of a command after a masked value that is glued to a separator
  * A session id carried in a web address (jsessionid or sessionid) is hidden like other address credentials before text reaches the model
  * Monitor commands with non-ASCII web addresses no longer crash the task view
  * Pasting a large block under load no longer occasionally strands its first character outside the collapsed paste placeholder
  * Keep subagent follow-ups working after resuming a session whose latest checkpoint was written with capture enabled, instead of failing the send with a session-read error
  * Setting a goal right after resume no longer fails with a goal-store custody error while the previous session-log write settles
  * Preserve original instructions across context compaction
  * Session views stay readable while the server cleans up old sessions
  * Resuming a session after an automatic context checkpoint keeps its todo list, so the todo reminder and later compaction summaries show the accepted items instead of an empty list
  * An automatic history-preserving checkpoint (opt-in via `context_compaction.periodic_checkpoint_bytes`) now carries the reminder budgets inherited from earlier turns and waits for a turn's first model reply before publishing over an undelivered message, so the next turn keeps its due reminders and never compacts away text the model has not seen
  * Turns under the denyUnmatched approval mode no longer hang for about a minute after the answer is done
  * Switching sessions no longer fails when the previous session is slow to shut down
  * Scrolling back through an open session whose saved history stopped updating no longer shows running work as failed; loading history newer than the last save now fails with an error instead
  * Resuming a session after an automatic context checkpoint no longer re-records a skill you read earlier or changes the skill reminder's view of it
  * Keep loaded skill instructions when trimming old tool results
  * Reopen a session whose newest checkpoint cannot be replayed, instead of failing the whole open
  * Reconcile a saved reasoning effort against the selected model instead of failing the launch when the model does not serve it
  * Approved peer notifications wake idle agents by default and respect explicit delivery and wake settings
  * Resume workflows from the session copy you opened instead of a stale source path
  * `serve --no-session-log` sessions now emit live frames — `turn/started`, `turn/completed`, `session/statusChanged`, item events, and `approval/request` presentation — instead of acknowledging a turn and going silent; approvals parked under the profile's prompt-unmatched ceiling become visible and answerable
  * Let a resumed session send a follow-up to its dormant subagent after a periodic checkpoint instead of failing the send and repeating the subagent's earlier result
  * Resuming a session in the terminal app after its context was compacted delivers, exactly once, the messages from other sessions that were accepted but not yet delivered before the compaction
  * Work status reports when background Bash commands finish
  * Apps connected to `muse serve` can show a manual compaction as running while it runs, not only after it finishes
  * Start sessions when the app data folder is group-writable


  * Scrolling back through a session that is not open reads its saved view instead of rereading the whole session log
  * Long sessions with large retained task failure messages no longer re-copy that text on every refresh
  * Finishing background commands and monitors no longer rescan the whole transcript in long sessions
  * /fork no longer stalls on large session stores
  * Refreshing a session with a generated workflow child no longer rereads and rebuilds all of its settled task history on every refresh, so long workflow sessions stay responsive
  * `/resume` and `muse resume` find new sessions already listed, so they have less to catch up on when they open
  * Repeated scheduled prompts can use less space when created and delivered within the same run before compaction, while keeping distinct occurrences


  * `model/list` rows now carry each model's described reasoning-effort levels (`reasoningEffortVariants`, with the catalog's per-level display strings) and the row's catalog default (`defaultReasoningEffort`), so Muse session protocol clients can render the effort picker without guessing
  * Expanded peer message rows show readable message details instead of internal status fields
  * Forking shows a progress status in the chat until the new session is ready


  * A long session keeps its live view running when view checkpointing falls behind, instead of going dark
  * Unknown peer message results stay unresolved instead of borrowing a known delivery status
  * After a crash and reopen, a re-asked tool approval shows the arguments the model wrote again, not the runtime's internal version of them
  * Scrolling back through a session while a turn is still running no longer shows the running tool call as failed
  * Sessions below `max` effort, and every model other than Muse Spark 1.3 at `max`, get the fuller system instructions back — including the verification, evidence, and professional-objectivity guidance — while Muse Spark 1.3 at `max` keeps the trimmed version. Later formatting and summary improvements are kept in both
  * Stop failed session recovery from incorrectly quarantining pending subagents
  * Sessions on the Muse Spark 1.3 contributor model now get the todo, memory, and goal reminders below `max` effort, matching the other 1.3 models
  * Interrupting, cancelling, unqueuing, compacting, or steering a turn from an older session, or one the server started itself (Goal steps, reminders, scheduled runs, queued follow-ups), no longer fails with `invalidParams`; IDs the server creates for turns and approvals are now UUIDv7
  * Repeating `work_stop` for a stopped subagent reports its terminal state
  * Support `Ctrl+J` for newlines in feedback and editor inputs
  * Use `Ctrl+Alt+B` to background commands when tmux intercepts `Ctrl+B`, with matching shortcut hints
  * Keep task controls scoped to the selected session, including after recovery
  * Preserve each user input's identity when restoring compacted context
  * Completed Workflows show one accurate status and keep the full result available in details


  * Long sessions with many completed workflow-child tasks stay responsive instead of re-scanning retained task history on every child update
  * Long-running sessions stay responsive when the task list refreshes


  * Session protocol clients can list a session's invocable skills with `skill/list`, receive `skill/changed` updates, and invoke a skill directly through a `turn/start` skill input part
  * `muse serve` clients receive live session status changes and an attention flag when a session has a pending approval or input
  * The serve protocol can now report your remaining subscription usage on demand — `usage/read` returns the last-seen 5-hour and weekly windows without spending a prompt, and `usage/changed` pushes updates when they move
  * Ctrl-R prompt history search gains a per-gesture scope: `Ctrl-S` cycles this session, this project, and everywhere, with the scope shown in the search row
  * Save MCP tool and network destination approvals across sessions with Always allow
  * Continue local Claude Code or Codex sessions with `/resume-claude` and `/resume-codex`
  * `/plugins install` accepts `--scope user` or `--scope project`, so a local plugin can be installed for the project instead of only for you
  * `muse serve` now pushes a best-effort `session/viewHealthChanged` notification when a session's live view becomes unavailable, with the reason, so clients need not wait for their next read to learn it
  * Set `MUSE_SKIP_PROMPT_HISTORY=1` to stop saving new prompts to history; prompts already saved still load and recall normally
  * The Errors tab's detected-plugin row now asks before installing a detected plugin, instead of installing it the moment you press Enter
  * The exported session protocol schema now describes the `task/background`, `task/stop`, and `task/stopAll` commands
  * Choose a local Claude Code conversation in `muse resume` and continue it in a fresh session
  * Choose the Codex source in `muse resume` to continue a local Codex conversation in a fresh session
  * A hook can declare an `onFailure` fallback — when the hook fails (non-zero exit, timeout, or invalid output), the declared successor runs as an ordinary hook at the same event and can ask for your approval; a successor can never loosen a decision, widen the original tool call, or grant approval itself
  * Choose a local Claude Code or Codex conversation in `/resume` and continue it in a fresh session
  * `/permissions` (choose what Muse Code is allowed to do) is listed in the slash palette, Help, and inline completion instead of being hidden
  * Install the Python SDK from PyPI — muse-code-sdk and its wire-types companion muse-code-msp
  * Resume a session by its exact Session Name with `muse resume <name>`
  * Native subagents whose spawn result shows a Work ID can be stopped with `work_stop`
  * Choose which fields appear in the bottom status bar with `/hud`, with live preview and saved preferences
  * `muse exec --output-schema <FILE>` makes the final answer schema-shaped JSON by sending the file's JSON schema with the request
  * After a failed tool call, a `PostToolUseFailure` hook (or a failing hook's `onFailure` successor) can propose a corrected call through `updatedInput`; the correction re-runs as a new call through hooks, policy, and approval, bounded by the declared `onFailure` chain depth
  * Session protocol clients can opt in to a live session-list stream — request the `sessionListStream` capability at `initialize` to receive `session/listChanged` with the updated row instead of re-polling `session/list`
  * Sandboxed Bash commands on macOS can request one-time approval to connect to specific Unix sockets
  * Plugins that declare Claude-format agents now install and publish those agents as reviewable Agent Definitions, and unsafe or duplicate agent declarations are rejected at install instead of being silently ignored
  * `resume <id> --no-session-log` replays a saved session read-only and says up front that nothing is being recorded; `resume --last` and the startup picker still need session logging
  * Preview pending agent messages above the composer with sender labels
  * `plugins inspect` shows a Claude plugin's agent inventory with each agent's review status, and keeps showing it after the plugin's source files are removed
  * `/rename` aliases `/name`
  * `plugins approve` and `plugins reject` accept plugin agent selectors and persist review decisions safely
  * Native subagents can now be inspected with `work_status` using their Work ID; the status shows their spawn-time state
  * The TUI Plugins screen shows each Claude plugin's agent count, one row per Agent definition with its review status, and the passive Agent inventory alongside the live package review
  * Review pending plugin hooks at startup, with options to trust them or continue without approval
  * Claude plugin command and skill `allowed-tools` declarations can now be reviewed in plugin review, and an approved declaration skips approval prompts for matching tool calls while that command's or skill's invocation turn is live
  * Switch between the main conversation and a side chat with `Ctrl+/` without losing drafts or interrupting either run
  * Added an observation-only `Interrupt` hook that runs when you cancel a turn with Escape
  * `/bug` reports a bug with the type already selected
  * Use passive FTP from sandboxed commands with network approval
  * The exported session protocol schema now types the `session/started` and `session/closed` lifecycle notifications, so generated clients decode the first frame a session broadcasts instead of hand-parsing an untyped payload
  * `/models` picker now offers a reasoning-level step right after each model switch
  * Renaming a session now pushes the updated row to `session/listChanged` subscribers — your own accepted `session/rename` streams instead of waiting for the next `session/list` poll
  * Press Delete on a supported settings row (`/settings`) to reset it to its default — the saved choice is removed and the setting returns to what it would be without it (some rows take effect next session; rows without a reset say so)
  * `/copy` now opens a scope picker over the last response when it contains code blocks or ran shell commands, so you can copy the full text, one block, or one command; Enter copies, `w` writes the focused item to a file, and the Always row (or the new Copy full response setting) skips the picker from then on. `/copy N` targets an older response
  * `muse resume` and `/resume` now list sessions with a damaged log by their ID; choosing one starts a new session that continues the work from that log, which is left unchanged
  * Inspect recorded cross-agent links with `muse trace inspect --session-log --causal`


  * The startup resume picker's "session already open" notice now names the process holding the session (pid, host, and lock age) and, when that process is on your machine and still running, shows the exact `kill` command to free it
  * Prompts saved by earlier versions and prompts from other projects no longer show on Up/Down; find them with `Ctrl-R`
  * Up/Down prompt recall shows only prompts from the current project, starting with this session's
  * Todo, memory, and goal reminders are on by default only in muse-spark-1.2 and muse-spark-1.3 sessions below `max` reasoning effort, and off by default elsewhere
  * Muse now gets guidance for saving your first memories and importing local Claude Code or Codex memories
  * Subagent results report their working folder, starting commit, excluded parent changes, and cleanup status
  * Image and video attachments now keep numbered references across prompts and replay
  * `@muse-code/sdk` now versions in lockstep with Muse Code, so the SDK version matches the release it ships with
  * Voice input is enabled by default on Windows x64 and ARM64
  * `muse exec` reports retained subagent workspace paths and setup or cleanup failures on stderr
  * `/upgrade` and subscription quota guidance are now available to everyone without a launch flag
  * New subagents receive explicit guidance to follow parent task updates within the user's constraints and their existing permissions
  * Align `/usage` card styling with `/status` and `/mcp`
  * Running `resume` with `--no-session-log` now says the flag turned session logging off, how to resume, and that sensitive-mode launches always set it
  * Live tool activity uses the same pulsing diamond as Thinking
  * When the skills catalog must compress entries to fit, compressed skills keep their short description, plugin and prompt-named skills keep full detail first, and the catalog and `/skills` say how many entries were compressed
  * Agent tree commands now reject non-sound ancestry while keeping healthy branches controllable
  * Preserve shell output colors in `Ctrl+O` and `!` commands on supported terminals
  * `/resume-codex` and `/resume-claude` ask which session to resume when no session ID or log path is given
  * Show context Warning/Blocked alarms as a percentage whenever the provider's context limit is known
  * Subagent views show workspace paths, base commits, and cleanup status, including after reopening a session
  * Claude plugin skills that declare `allowed-tools` now load with plugin status `partial` and a compatibility row for `allowed-tools`; a malformed `allowed-tools` value rejects the plugin
  * Work status results show a plain-language summary instead of raw JSON
  * Workflow results show where child tasks ran and whether their workspaces were kept, removed, or could not be cleaned up
  * The built-in grill skill credits the upstream skills it adapts, and the core plugin ships their MIT notice
  * Recover prompts cleared with `Ctrl+C` from prompt history
  * Recurring scheduled prompts give the agent an expiration countdown on their final three runs
  * Built-in capabilities activate without asking for review
  * Foreign hooks only ask for re-review when their own command or script changes
  * Whole-plugin `plugins reject <plugin-id>` reports how many trust rows it disabled instead of listing each capability
  * Keep pending peer-message sends running in the background after the initial wait
  * Feedback reports can include redacted local trace files after you approve file attachments
  * `/stop` and Tasks Stop actions now use the same durable Work Stop path for workflows, background commands, and monitors
  * Avoid repeated plugin hook approval after script-only or metadata-only updates
  * Clarified Name and Description in `/name` help and resume search
  * Quota in the HUD no longer shows a `(stale)` suffix
  * Keep later session message status updates in the sender's conversation without repeating the original message
  * SDK clients can discover each model's supported reasoning-effort choices
  * Vim composer editing is available; turn it on for the session with `/vim` or persist it with `tui.editor_mode` set to `vim`
  * `/plugins` no longer lists the TBH Reminders row — bundled reminders run invisibly like every other builtin
  * Message results show receipt details alongside the send outcome
  * The `monitor` tool is now available by default
  * `/skills` list rows for third-party skills show a short source tag (e.g. `[x] threejs · threejs.org`), and `skills inspect` reports the skill's `source` and `license`
  * Built-in grill skill ships cleaner instructions with corrected upstream credit
  * Long assistant answers now show up to 300 lines before folding behind `ctrl+o`
  * Session Name lookup reports former names as unknown and lists affected UUIDs in recovery errors
  * Startup memory summary keeps more of your saved notes before trimming
  * MCP plugins can declare literal environment values and named host variables
  * Plugins with up to 20,000 files and folders now install instead of refusing over 4,096
  * Prompts with many media labels, malformed markers, or unpaired marker text are scanned in one forward pass instead of repeatedly searching the remaining prompt, so composer history, launch, and retraction stay responsive on long prompts
  * When asked for a short summary, the agent names user-visible features and stops — no run instructions, ports, file inventories, or version strings
  * Plans stay in chat and clearly tell you how to start or revise the work
  * Allow sessions to share the same name
  * When a file edit finds no exact match, the failure now names where the snippet appears at a different indentation and by how much it is shifted, so the retry can be issued with the file's own indentation instead of guessing
  * New sessions at `max` effort now allow 64 concurrent agents including the main agent, matching `ultra`; set `agents.execution_capacity` to keep a smaller pool
  * Resume search now matches the Settings input, with a visible cursor and the end of long searches kept in view
  * Pasted text now searches sessions in both `/resume` and the startup resume picker
  * Submitted prompts appear dimmer while held above the composer awaiting a response
  * The resume startup progress row (muse resume) now breathes with a ◆/◈/◇ diamond glyph (like the working-activity row) instead of a braille spinner, brightening and dimming smoothly with the breath
  * Subagent, workflow, and background terminal rows in the session tree now breathe with the diamond activity glyph instead of a braille spinner, and finished rows show a static diamond in their success or failure color


  * **Security:** When `settings.json` cannot be read, feedback and diagnostic upload stay off instead of turning back on over a saved opt-out
  * **Security:** Prompts carrying a credential in a recognized format — a token with a known vendor prefix such as `sk-` or `ghp_`, credentials in a URL, an `Authorization:` header, a private key, or `/login` with its argument — are no longer saved to prompt history or offered by recall; prompts saved before this change are unaffected
  * **Security:** The local prompt-history file and its lock file are now created owner-only, so the workspace paths and session ids recorded beside each prompt are not readable by other accounts on a shared machine; a history file that already exists keeps its permissions until the store is next rewritten at the entry cap, when the owner-only replacement takes over
  * **Security:** Plugin agent definitions now bind the plugin package contents into their review approval, so a previously approved agent shows as modified and stays inactive until you approve it again in the plugins drawer
  * **Security:** Background Git status checks now run inside the sandbox, so a program named in a workspace's Git configuration cannot change files on your machine or reach the network
  * **Security:** Plugin agent definitions are no longer loaded from a stale or tampered installed record; a stale record asks for a plugin refresh and a tampered one is refused as an inventory integrity failure
  * **Security:** `MUSE_TRANSPORT_TRACE` no longer prints your API bearer token when a request is retried after the credential refreshes
  * **Security:** Windows sandbox Root:Read now grants the sandbox group read-only access through an optional background worker; existing write, credential, token, desktop, Job and network limits remain
  * **Security:** The Linux sandbox now drops every capability before running a command, so sandboxed code can no longer unmount the sandbox's own protective mounts
  * **Security:** Subagents keep their admitted permission authority as a ceiling. A committed human mode change reaches running subagents at their next action in either direction, but never widens one beyond that ceiling; a request already pending keeps its captured posture
  * **Security:** Sapling repository commands now run inside the sandbox, so a `[hooks]` entry in a repository's own config can no longer execute unconfined when a workspace opens
  * **Security:** Limit TCP network approval rules to the exact host and port
  * **Security:** Redact credential-like values from provider error request and trace IDs
  * Keep the todo list up to date when long sessions compact older context
  * Active goals keep making progress after a mid-run update instead of stalling
  * A command that reaches a session just as it stops now fails cleanly instead of waiting forever for its reply
  * A video attached to a model that cannot accept video no longer breaks the session with a repeating API error; the video is skipped with an inline note and the conversation continues, including for sessions already stuck before this fix
  * A resumed workflow that replays its previous result now settles the workflows row instead of spinning forever
  * Collapsed tool headers fit narrow terminals while keeping reminder and goal outcomes visible and marking shortened text with an ellipsis
  * Improve recovery of queued subagent messages after interrupted session saves
  * Completed subagent command rows no longer reappear when switching between Main and child views
  * Subagent commands accept requests containing extra fields
  * Forking preserves user messages when the initial prompt changes after a reminder
  * A session started while the session-name registry is briefly locked still gets its name once the lock clears
  * Context compaction no longer reports you as logged out after `/login`
  * Skills opened with `read_skill` now show their folder location, so helper files open on the first try
  * Errors for invalid subagent tool lists explain the cause instead of suggesting an ineffective retry
  * Pressing `p` to resume a paused Workflow no longer answers "resume handoff unavailable" when the monitor still holds a stale stop snapshot; the typed resume handoff reaches the runtime
  * Allow `git init` on Windows around empty `.git` directories while preserving protected metadata and existing access denials
  * Goals recovering after a restart keep the finished update instead of starting it over
  * Preserve conversation output when loading history needs a retry
  * Memories saved after a session starts, on this or another device, now show up in that session at the next turn instead of staying hidden until restart
  * Pressing Up to recall a very large prompt from history no longer floods the composer with the whole text — it comes back as the same `[Pasted Content N chars]` placeholder a fresh paste shows, and Enter still sends the full original prompt
  * When your saved prompt history cannot be read, the footer now says so and names the file instead of starting up as if you had none
  * Sessions whose history view was poisoned by a since-fixed defect recover on the next open instead of staying empty
  * Trusted project `.mcp.json` files now load MCP servers and override user settings
  * A command still waiting for its acknowledgement when a session stops now fails at once instead of waiting out its whole budget
  * A session without a resolved model (for example a first run without a plan) now fails each prompt with a clear "no model configured" message instead of sending an invalid request and showing a provider 400 error
  * Show recovered task failures in the session timeline after restart
  * `read_skill` no longer fails with unknown-skill after a plugin is installed or updated from another terminal; the session picks up the current packages on the next prompt submit
  * Retyping a prompt in a different project saves it to that project's history instead of silently dropping it
  * Keep subagent cancellation retries scoped to their original parent session after restart
  * `/new` and `/clear` start the fresh session with the `/effort` level in force when you typed the command
  * A failed `muse exec` run now shows the recorded reason on its final stderr line instead of a generic exit message
  * One malformed model catalog row in settings no longer hides every model of that provider
  * Context compaction preserves the todo list across turns
  * Restore queued subagent input state when resuming from a checkpoint
  * Resuming a workflow now keeps healthy tasks available when one task has invalid recovery state
  * The TypeScript SDK declares `@types/node` as an optional peer dependency, so package managers surface the types install strict consumers need instead of missing-type errors
  * Explicit tool selections consistently limit the main conversation's tools
  * A session no longer becomes permanently stuck after the model tries to call a tool that is not available; the invalid call is automatically corrected on the way to the model and the session keeps working, with no conversation history removed
  * Manual and automatic context compaction work after multiple tools run together, including after restarting a session
  * Keep emoji and joined text intact in terminal tab titles
  * Workflow child activity appears reliably when a child run starts
  * Resuming a rewound conversation no longer sticks the footer on the tasks-still-running warning once the original session has ended with no live tasks
  * Preserve working directory context for pending tool approvals and their hooks
  * Pasting Windows image paths with spaces creates an image attachment
  * `/goal set` issued during a run that is then cancelled delivers once a later turn finishes instead of stalling
  * Expanded Workflow blocks label every agent row by name instead of a raw session id
  * Interrupted goal runs no longer stall on resume with the goal stuck active
  * Preserve Windows sandbox credentials and stored permissions when upgrading sandbox setup
  * Messages sent to Claude Code include the command for replying to the source Muse session
  * A first run with no interactive terminal now stops with a message naming --trust-workspace instead of waiting on the workspace-trust prompt
  * Background reminder agents now follow the same permission setting as the session that started them
  * Subagent status shows the command, elapsed time, and latest output when a background command keeps the child running
  * Human-approved `require_escalated` commands run under restricted permission profiles
  * Keep the main conversation usable when subagent input recovery fails
  * Plugin agent definitions reviewed before the source-bound trust review now show a one-time notice explaining why they resolve modified and that reviewing them again clears it
  * Apply Windows read-deny rules to the shared sandbox group and protect their saved state
  * Subagent settlement warnings appear in the parent conversation without disrupting typing
  * `settings.json` no longer drops an unrecognized top-level member in silence: startup now names each one (`reason=unknown_member location=<member>`, with the file path) while the rest of the file still applies, so a wrapped `{"schema_version":1,"settings":{...}}` document is reported instead of quietly losing its whole configuration
  * Restored guidance for Markdown tables, clickable links, and consistent answer formatting
  * Stopping your own persistent monitor with `work_stop` now settles the Workflow Stop receipt as succeeded instead of "manual reconciliation required"
  * The `/status` card ACCESS row shows the permission display name verbatim (Ask me, not Ask · me)
  * Agents keep running when session logs run out of disk space instead of failing while saving tool results
  * Preserve drafts, attachments and conversation history when opening and closing side chats
  * Reject conflicting command IDs before a new subagent followup changes conversation history
  * Preserve saved session activity times in the resume list
  * Prevent delayed terminal color replies from appearing in the input box during startup
  * A warm `session/resume` on a session started with a `workspaceRoot` that carries MCP additions the loaded session was not built with is now rejected with `session_configuration_conflict` instead of acking success with the servers silently unattached
  * Keep delayed side chat results in the conversation that started them
  * Stop unanswered questions from blocking input after resuming an interrupted session
  * MCP stdio server processes no longer outlive the session when its terminal or process is killed on Linux
  * A launch prompt longer than the screen no longer leaves its own tail and footer in terminal scrollback above the committed prompt
  * `work_status` calls now show a readable "Checked work status" header instead of the generic "Used tool operation" fallback
  * Re-sending a turn interrupt after the app restarts now returns its original accepted answer instead of a spurious rejection
  * Forked and rewound sessions keep mid-turn instructions (including attached images) sent while a goal reminder fired in the same turn
  * Receiver limits declared under `local_session_messaging.receiver_limits` in settings.json now bound the peer-message receiver in the TUI and `muse exec` instead of being ignored; an out-of-envelope or malformed entry now makes that receiver refuse every peer message for the session (the session itself keeps running), where before it was silently dropped
  * Workflow launch preparation refusals no longer leave successful completion receipts
  * Returning an unanswered prompt to the composer with `Esc` or `Ctrl+C` no longer shows an `Interrupted` notice
  * Subagent commands in restored sessions remain recorded across crashes
  * Approval prompts raised by subagents now appear in connected clients on the parent session and can be approved or denied there
  * Recover from subagent startup failures without leaving the child active or blocking later work
  * Resume interrupted workflows after a restart without dropping or duplicating the recovery notice
  * Keep background run results in the conversation that started them
  * Tree header return hint names the workflow it returns to
  * Honor the Context option in `/hud` without enabling an experiment
  * Limit `Ctrl+O` history expansion to at most ten recent terminal screens
  * The `search` tool accepts `output_mode: "content"` as an alias of `text` instead of rejecting the call
  * Keep tool-returned images attached to their matching tool results when using Meta models in tool batches without video
  * Preserve every image label and attachment association when a media-bearing turn is rewound or forked
  * Multi-stage approvals no longer hang in the TypeScript SDK — `session.onApproval` is re-invoked with the refreshed requirement when the host advances a compound approval to its next stage
  * Use Unicode, spaces, punctuation and single words in session names with `/name`
  * A gate override banner printed at the start of an interactive direct resume now stays visible above the resume progress instead of being erased by the spinner, which also no longer leaves a stale "Preparing resume" row behind
  * Keep a pending tool approval out of the review list until its request is durably recorded
  * Vim mode redraws no longer clear terminal scrollback
  * Zed (ACP) adapter: session/set_mode now works — switching approval mode from the agent panel no longer fails with "Method not found"
  * `muse mcp login` now keeps and reuses its OAuth client registration across logins (no more one-new-client-per-attempt), asks for the same scopes at registration that it uses at authorize (fixes `invalid_scope` on servers like Clerk), and answers the browser callback tab with a "you can close this window" page — or the error name when authorization fails
  * Slow stdio MCP servers now connect on the first try instead of restarting during startup
  * Resuming a session with a different `--model` now keeps that model on later resumes
  * /clear and /new now refuse a damaged outgoing session journal before switching and name the validator failure instead of blaming session logging; a same-process retry after write access is restored succeeds on the first attempt
  * `/side` and `/fork` preserve images returned by tools when reopening saved conversations
  * Give Japanese halfwidth katakana voiced marks their own column so kana text is not clipped
  * Sessions served over `muse serve` now send turns to the model pinned at `session/start` or via `session/setModel`, instead of always using the default model
  * When a hook corrects a failed tool call, the corrected call and its result now appear in the transcript as their own entry marked as a retry of the original call; previously only the failure was shown
  * Subagent transcripts are readable over the SDK — `session/read`, `view/page`, and `item/readOutput` now accept the `childSessionId` that session items advertise, instead of answering "session not found" for a child transcript that exists on disk
  * Keep the session name and description in sync after `/name`
  * Native subagents stopped with Work Stop no longer fail again while the child finishes
  * Quitting after browsing `/resume` no longer crashes when session discovery is still running
  * `muse serve` now sends the interactive `approval/request` when a tool call parks on an approval while a client is attached, so session protocol and ACP clients get the permission prompt instead of a forever-parked turn
  * Scheduled-task data can be backed up while a session is running
  * Show retained subagent workspaces and cleanup failures when `muse exec` is interrupted
  * Make workflow names required in model tool instructions
  * A subagent's result that finished just before a context checkpoint is now readable after you resume the session, instead of being reported as never ready
  * Resumed sessions retain conversation context from interrupted tool calls
  * Missing reasoning history provenance is explained without claiming a provider switch
  * A `/goal` set typed while the previous run is still finishing keeps its usage and reminders attributed to that goal
  * Redirected subagents resume after their previous attempt settles
  * Readable default colors when attaching with tmux control mode
  * Retrying a session start after a host restart no longer fails because that host is cleaning up an unused session
  * Esc while browsing prompt history during a running turn restores your draft instead of interrupting the turn
  * Let Esc leave Vim editing mode before interrupting a running turn
  * When an onFailure correction's corrected call is itself rewritten by a PreToolUse updatedInput, that rewrite now counts as exactly one attempt against the same declared chain depth instead of a free extra attempt
  * Long pending-input queues preserve the composer and bottom bar in short terminals
  * Agent Tree capacity rejections now show the exact cause and next step in the TUI
  * Preserve agent recovery state when restarting a session
  * Resumed workflows keep their Work ID and show the correct target for the next resume
  * Keep recovered Workflows responsive when a missing child history is quarantined
  * Forking or rewinding a session with a persistent monitor no longer silently drops the monitor's wake turns from the branch's model context — the branch now conditions on the same wake bodies and answers the original conversation did
  * V1 workflows reject missing or blank names with a retryable error and include the current name in resume guidance
  * Keep completed tool failures from hiding later assistant replies
  * Prevent duplicate message delivery after reopening a compacted session
  * Stopping an approved Bash command after restart now follows the shared Work Stop path and records its real cancelled terminal
  * A persistent watch armed while `muse exec` is settling is stopped with its receipt instead of failing to start
  * Subagent input status stays correct after interruption and resume
  * Clear queued input and show the reply when Enter arrives as a turn finishes
  * Agent path-length rejections report byte counts and guidance for shortening the path
  * Sessions with one damaged background task now reopen with healthy work still available
  * Parent task updates guide the same running subagent on its next eligible model call, without restarting it; downgrading is unsupported when resuming a subagent that received one of these updates
  * Accept fenced reports in workflow recovery evaluations
  * A persistent `ws` monitor caught by exec end-of-run while still connecting now stops with its normal receipt (stopped terminal plus stop notice) instead of failing the start with no receipt
  * Reject duplicate keys in standalone Agent Tree authority records before decoding
  * Committed Agent Tree Spawn retries remain replayable when a later command has an unconfirmed write
  * Keep subagent background command results in their own conversation
  * Resume sessions whose failed or cancelled runs lost tool results, and recognize native Windows disk-full errors during log retention
  * Launching a subagent without an agent type now trims the requested tools to what the parent has instead of failing
  * Keep Work Stop responsive while cancellation settles and report unconfirmed stops after 30 seconds
  * Several images sent into one turn keep their separate numbered labels when the session is resumed
  * Forked sessions keep the correct conversation history after compaction
  * A project `.mcp.json` entry with Claude's `"type": "http"` now lights up as a streamable-HTTP server instead of disabling all MCP
  * Resuming a session and prompting right away no longer skips peer messages that were already waiting for it
  * Tools approved after a restart keep their original run identity
  * /side and /fork no longer refuse a session because an earlier tool call was cancelled while it was still running; the cancelled turn keeps its committed output with the standard pending-tool placeholder, matching what /resume replays
  * Declining workspace trust now also stops the background Sapling snapshot commands from running in that workspace, and a session with no workspace configuration is treated as untrusted
  * Refuse session forks when retained history cannot establish consistent delegation settings
  * Paste text into clarification answer notes and custom choices
  * Keep installed plugin files available while their capabilities are being loaded
  * Finished background tasks no longer stick in the subagent tree — press `x` to dismiss one, or it retires on its own after 30 seconds
  * On resuming a session mid-correction, a corrected tool call now appears next to the call it retried instead of at the bottom of the transcript
  * Typing right after approving a command no longer loses the first `p`, `y`, or digit to the finished approval prompt
  * Typing a plugin skill name in the `/` palette shows one row instead of both `/name` and `/plugin:name`
  * A steer you send while a reviewed command's or skill's turn is running now ends that turn's approved-tool suppression even when the steer itself is rejected, so the turn's next matching tool call asks for approval again
  * Sessions created by `muse exec --session-id` with `--yolo`, `--disable-approval`, or an explicit human permission profile now publish context checkpoints like TUI sessions, so resuming them reads only the newest checkpoint plus its suffix instead of replaying the whole log
  * Generated plugin runtime files no longer disable an otherwise valid plugin
  * Plugin skill reads keep their selected files available across plugin updates
  * Refuse unsafe image replay when retained session authority is missing or ambiguous
  * After a blocked command is corrected and succeeds, the assistant reports the corrected result on the current turn, not only after the session is resumed
  * An open child thread view refreshes its status card when the child finishes instead of showing running until reopen
  * Retry a peer message whose receiver briefly answers owner_unavailable instead of dropping it after the first attempt
  * Previously approved plugin hooks carry over once without re-approval after upgrade; later declaration changes still require review
  * Start default plugin installation after headless startup finishes so a stalled clone cannot block startup plugin reads
  * A subagent result that arrives after its turn has finished no longer breaks resume of that turn or blocks later context checkpoints
  * Trust prompt actions now appear directly after the workspace safety text
  * The `/feedback` note screen now answers arrow keys, Home/End, and Delete so typed feedback can be edited in place
  * Peer message summaries retain reported progress when no final send outcome is available
  * Messages accepted by another app no longer appear as unsent
  * A reviewed plugin command no longer skips the approval prompt when it reaches a symlink planted inside the installed plugin package, and every `read_file` path refuses to follow a symlink inside a plugin package instead of only the direct one
  * A peer message admitted while the session is idle always reaches the very next turn, even when the runtime is CPU-starved
  * Resuming a paused workflow after restarting lets its new child submit the result
  * An expired or rejected credential reported after a response starts streaming now shows as a sign-in problem instead of a model error
  * Malformed message receipts no longer use the normal sender status marker
  * Queued parent updates stay visible in the child view through exit and resume
  * Subagent rows show queued parent-message counts, and child views distinguish queued messages from delivered messages
  * Prevent Windows sandbox permission failures after repeated commands
  * Preserve browser sign-in URL parameters on Windows for `muse mcp login`
  * First-login sessions on muse-spark-1.3 models now show max reasoning effort immediately instead of high until restart
  * Downgrade-save-upgrade cycles no longer re-run the one-time legacy hook trust amnesty
  * Side chats (`/side`, `/btw`) now use the main session's history to answer questions about its work, progress, or status instead of claiming they have no context
  * Recover background task handles after context compaction so active work can still be stopped
  * Peer message headers preserve waiting, held, and unavailable states. Generic rejection and missing-target results now use "Message status"; admission timeouts, expired reply contexts, and unsupported requests use warning-colored "Message status" headers
  * A resume refused at startup no longer duplicates a session-log sequence, so the session log stays readable afterwards
  * `plugins validate` and `plugins install` now warn (`agent-definition-unsupported`) and name the file when a plugin Agent Definition resolves no identity — for example a `name` outside the `^[a-z]+(?:-[a-z]+)*$` grammar — and `plugins inspect` carries the closed reason; the definition was already inert but nothing told the author
  * Tab-completing a slash command that takes an argument (e.g. `/effort`) now leaves one space after the command, so typing the argument no longer fuses it into the command name and sends it to the model as prose
  * `/side` and `/fork` no longer refuse a session whose earlier turn died while a tool was running; that turn is left out of the branch exactly as it is left out of a resumed session, a side chat survives its own interrupted turn, and a rewind past a turn that failed at the provider no longer carries that failed prompt into the child
  * Steering a running turn stops a reviewed plugin command from skipping approval prompts right away
  * An approved plugin `allowed-tools` rule such as `Bash(cat ${CLAUDE_PLUGIN_ROOT}/notes.md)`, where the plugin folder placeholder is not the first word, now skips the approval prompt for the command it describes instead of asking every time
  * Verified peer messages show receipt progress, keep receipt conditions visible when expanded, and preserve full message text; safety refusals hide the body. Accepted messages keep normal grouping, and unknown results retain their diagnostic details
  * Unconfirmed peer messages stay separate instead of appearing as a successful send count
  * Subagents keep large structured results instead of failing the submission
  * Hook-blocked prompts keep their source and reason visible in the conversation, including after reopening the session
  * Resuming a session after a clean exit no longer marks a long-completed turn as interrupted when its compaction checkpoint was followed by a late background-task notice, and a session already carrying that stale mark opens and accepts prompts again instead of failing every message and /compact with a duplicate-terminal projection error
  * Plugins installed just before a capability scan are no longer silently skipped while other programs are being launched
  * Installing a Claude plugin no longer fails when one skill or command writes its `allowed-tools` `:*` marker in a place Muse cannot use; that one rule goes inert and the rest of the package installs
  * `/compact` after a background-task notification now compacts the latest conversation turn instead of answering "no compactable run is available"
  * Restore compaction for older saved sessions hosted by `muse serve`
  * Background commands started by subagents stop without timing out
  * Paste clipboard images on Linux, with `Ctrl+Alt+V` as an alternate shortcut
  * Workflow sub-agents keep repository instructions instead of losing them
  * Retry transient macOS Keychain reads and preserve unsent messages when credential access fails
  * Preserve conversation context when forking sessions with unfinished turns or unrecognized history records
  * Conversation summaries follow the selected provider after an account change
  * Peer messages with a receipt but no send outcome show the available receipt progress and full message text when expanded; they remain unresolved in message groups and batch status
  * Stopping a background task no longer shows as unresolved once it has stopped
  * Quitting after a resumed workflow finishes no longer warns about its earlier paused tasks
  * Show the process observation error when MCP cleanup must keep waiting
  * `/skills` shows a credited skill's full source URL under the selected row
  * Toggling a skill in `/skills` no longer flashes the status bar
  * Sessions you leave with `/new`, `/clear`, or `/resume` can be resumed from another window right away instead of being reported as already open
  * Resumed workflows stop showing as running after their recovered agents finish
  * Resuming a conversation keeps earlier messages after a prompt is taken back
  * Withheld peer replies hide message text and private identifiers
  * Plain `muse exec` shows progress while retrying an interrupted model turn
  * A resume that is refused at startup no longer writes anything to the session log; the previous run's crash marker now lands together with the resume record only when the resume succeeds
  * Git over SSH uses system SSH configuration correctly on Linux
  * Side chat follows Main for message steering, queueing, and draft recovery
  * While an approval is waiting, typing no longer leaks into the hidden composer and Enter approves the selected choice instead of sending the draft
  * Approving or denying a tool action now works after you rename a session; the decision no longer fails with an "approval not found" error
  * `write_file` and `edit_file` no longer fail with "tool output storage failed before result publication" when the Muse data directory is on NFS or another filesystem without renameat2 flag support, and the local session registry stops logging "Invalid argument" there
  * Keep delayed terminal color replies out of the input box
  * On-request approval now prompts before `sl hide` and `sl phase --secret` instead of auto-allowing them
  * Oversized session records and traces attached to /feedback are truncated to fit instead of being dropped
  * Rewind in long sessions now drops history the latest compaction checkpoint already covers, keeping memory bounded and the picker scoped to entries after that checkpoint
  * Workflow authoring guidance preserves large child result references and explains compact summaries and file artifacts
  * Paged transcript history, live-stream replays, and approval replies now number events like the live stream when the model reports context usage, so paged history lines up with live updates in most sessions
  * Avoid duplicate background compaction cancellations after a temporary storage error
  * Keep images and compatible reasoning when continuing or compacting Muse sessions
  * The `/status` context row keeps projecting after a fast follow-up turn instead of falling back to not projected
  * Resume saved subagent launches after restarting a session
  * Resumed Workflow monitors stop spinning after followup agents finish
  * Checkpoint suffix writing no longer rescans all retained session records for every distinct task owner, so resuming sessions with many subagent-owned tasks stays fast instead of slowing quadratically
  * Fixed startup failing with `meta provider resolution did not construct its credential-provider handle` when a saved login was paired with a keyless custom endpoint; the session now starts without the withheld credential
  * The resume picker and `--last` no longer offer sessions that another Muse window is still using; they reappear once that window exits
  * An MCP server's `tool_timeout_sec` above 600 seconds now takes effect instead of being silently capped by the foreground tool deadline, so long-running MCP tools can run to their configured budget
  * Mark read subagent results closed and display final text once
  * Preserve known message receipts when background tracking cannot start
  * Session protocol clients get a retryable `commandRejected` (`runtime_busy`) instead of an internal error when a session is busy and refuses `turn/start` or `turn/steer`
  * A new `/loop` job now runs until you delete it instead of stopping on its own after about a week — for a loop you started earlier, delete it and run `/loop` once more
  * Cancel unfinished SessionEnd hooks before they exhaust the session shutdown budget
  * Prevent macOS diagnostic messages from overwriting the input composer
  * The verify reminder's checker now runs at the session's own reasoning effort instead of a fixed level. Previously every session was checked at `high`, so a session thinking harder than that — `xhigh`, `max`, or `ultra` — was judged by a weaker model than the one doing the work, and a session below `high` was judged by a stronger one. Sessions at `max` keep the existing `high` checker; `high` is unchanged; `xhigh` and `ultra` gain a checker at their own level; and `medium` and `low` now get a checker at their own level rather than `high`
  * Make `work_status` report ordinary Workflow launches by their returned v1 work IDs
  * `muse login` and `muse auth set` save credentials again on Windows and Linux
  * Fix event-log errors when resuming work after tool output
  * Keep composer text visible while typing during an active run
  * A session no longer stays busy for the rest of the process after a finished turn's Goal accounting fails; the next turn starts normally while the accounting retries a few times in the background
  * Preserve Markdown formatting and handoff notes in conversation summaries
  * Reading or resuming a session you already opened no longer re-reads its whole history each time
  * Exit confirmation stops listing completed Workflows after a later prompt
  * Approving or denying a tool action no longer fails with an "approval not found" error in a session where MCP startup audit failed


  * Read-only MCP tools called in one model turn now run in parallel instead of one at a time
  * `muse resume` no longer hangs for minutes at "Initializing runtime" on sessions whose subagent logs carry many run generations — startup now reads each subagent journal once instead of once per run
  * Faster exit from long-running saved sessions
  * Resuming a long session needs far less memory for the pre-open log read, and hydration checks for the next keystroke less often
  * Resuming a long session no longer keeps a second copy of the whole saved log in memory while the session opens
  * Resuming a long session is about a third faster and uses less memory, thanks to a new memory allocator
  * Resuming a session with many runs no longer re-walks the whole saved log once per run while goal progress is recovered
  * Long sessions resume faster when a large amount of history follows the last checkpoint
  * Keymap validation in `tui.keymap` settings stays fast even when one action lists hundreds of bindings
  * Resuming a session with many orphaned or unreadable runs recovers them with a single shared history pass instead of rescanning the whole log for each run
  * Keymap validation in `tui.keymap` settings stays fast when bindings repeat one key under different spellings
  * Submitting a draft with many collapsed large pastes no longer slows down as the paste count grows
  * Long sessions publish a history-preserving checkpoint every 16 MiB of retained log (tunable with `context_compaction.periodic_checkpoint_bytes`; `0` disables it), so a later resume reads the checkpoint plus its suffix instead of the whole log; compaction keeps publishing its own checkpoints unchanged
  * Task-status refreshes stay fast in long sessions with many completed tool tasks
  * Reduce terminal lag when refreshing child command status in sessions with many completed tasks
  * Task-status refreshes stay fast in long sessions as more tool tasks complete, instead of slowing down with every finished task


  * Voice input is on by default on macOS: press `Option+V` to dictate, and manage it with `/voice`
  * Added a `/rewind` command that rewinds the conversation to an earlier input — same picker as double `Esc`
  * Pasted and dropped images get `[Image #N]` labels the model can see, so you can ask about a specific image by number; labels and their source paths survive resume, rewind, and forks
  * `/mcp` shows a live inventory of connected MCP servers and their tools in the transcript
  * Added a bundled `migrate` skill that imports your Claude Code or Codex memory notes and MCP servers into Muse Code
  * Set `MUSE_TRANSPORT_TRACE=1` to print raw provider request and response lines to stderr for debugging model calls; credentials are scrubbed
  * Sessions can be renamed over the session protocol with `session/rename` (with `session/nameChanged` notifications), and `session/list` carries display metadata — title, first user prompt, and branch
  * Edit-tool calls on the session protocol carry a structured diff fact — `patchSummary` line counts plus a durable `patchRef` — so clients can render what an edit changed
  * Programs driving a session can set a session-wide reasoning-effort default with `session/setReasoningEffort`, inherited across resume and fork
  * Workflows now run in `muse serve` sessions, matching what `muse exec` supports


  * New sessions start in the Auto-review permission profile: the same access as Ask me, with an automated reviewer deciding eligible approval requests; it falls back to asking you when the reviewer is unavailable
  * Permission selections are remembered and applied to new sessions
  * MCP tools whose server declares them read-only run without an approval prompt under on-request approvals
  * MCP server configs support `${VAR}` environment interpolation, and stdio MCP servers receive `MUSE_SESSION_ID`
  * The MCP handshake advertises protocol version 2025-06-18 on both transports
  * Hook payloads include the session's canonical `model_provider`, so hooks can branch on the active provider
  * Clearer, typed guidance when a sandboxed command is denied listening on a network port
  * Messaging local Claude Code sessions is more robust: interrupted sends cancel cleanly, stale late replies are rejected, and peer discovery shows whether a peer supports read receipts
  * `session/resume` runs the same startup reconciliation as a fresh launch, so work orphaned by a crash settles instead of staying stuck
  * Launching a subagent with an unknown agent type or an invalid task name is rejected with an explanation of what was wrong and which targets are valid
  * Every non-Main viewer's footer shows `Ctrl+C` to return, even when the view isn't focused
  * Scheduled-task rows keep long prompts to a single header line, and creation receipts are one line, with detail available on expand


  * **Security:** commands launched through wrappers such as `env` and `setsid` are reviewed as the command they actually launch
  * **Security:** changing the permission mode mid-session now applies to already-running tools at their next action
  * **Security:** MCP tool grants in custom agent definitions are validated against the prepared toolset instead of falling back to a legacy path
  * **Security:** the Unrestricted permission profile now behaves exactly like `--yolo`
  * Only the main and side sessions can prompt for user input; subagents no longer can
  * Smoother `/clear` and `/new`: the screen no longer blanks before the new session's first frame, keystrokes typed during the restart are kept and replayed in order, and a `Ctrl-C` in the restart window no longer kills the app
  * `/clear` and `/new` refuse trailing text on the command line with a usage hint instead of silently discarding it
  * MCP servers that fail to start after `/clear` or `/new` now surface the failure instead of staying silent
  * Double `Ctrl-D` over a pending approval opens the exit confirmation instead of force-quitting past running background work
  * With an approval prompt open and text in the composer, `Enter` goes to your message instead of being swallowed by the approval panel
  * Each guarded call in a parallel tool batch gets its own approval prompt
  * Permission selections committed during a session survive resume
  * Pending approvals survive a headless restart instead of inheriting the predecessor's abort
  * After a crash, a tool approval that was still waiting for your answer shows as unresolved on resume — never as already executed
  * Saving settings preserves the file's permissions and symlinks, and no longer writes an all-default `tui` block
  * MCP `startup_timeout_sec` is honored, and slow servers that emit newline-delimited JSON are admitted
  * An MCP server's `required` flag follows the winning configuration layer
  * An MCP server's `cwd` setting now sets the stdio server's working directory
  * Resuming is more reliable: resume no longer fails after compaction has pruned older history, on a session saved mid-way through parallel tool calls, on a checkpoint taken while a workflow was paused, on a checkpoint that went stale while the session kept running, or with "duplicate or non-monotonic" sequence errors; a run that cannot be rebuilt is set aside instead of blocking the whole session, and an empty saved session file is refused with a named reason instead of opening broken
  * A malformed tool call from the model no longer poisons the session: the model gets a clear error it can retry from, and sessions already saved with such a call resume cleanly
  * Forks and side chats are more reliable: they stay available after resuming from a checkpoint, keep messages and attachments that used to be dropped from the new branch, open on histories that previously failed with a read error, and branches created in quick succession keep their creation order
  * Your model and reasoning effort choices stick: forks and side chats start on the parent's model and effort, a per-turn effort applies to that turn's model requests, and turns the runtime starts on its own (like background-work wake-ups) use your settings instead of the startup defaults
  * Stopping and cancelling subagents is dependable across restarts: a stop or cancel in flight when the app closes is completed on the next launch instead of forgotten, stays in force after the agent is closed and reopened, and is not reopened by a late result from the agent's own children; restart recovery no longer revives, duplicates, or corrupts agents it should leave alone, and closing an agent's whole subtree no longer wakes the agents being closed
  * Background work reports in reliably: a live view opened before a background task produced output now fills in instead of staying blank, messages for a subagent's own subagents reach the right agent, and a finished subagent whose session can no longer accept results settles instead of waiting forever
  * Workflows start and finish cleanly: an invalid workflow source is rejected before anything launches (and `muse exec` JSON output stays clean), a finished workflow agent with a missing or invalid report settles instead of leaving the workflow waiting, and resuming mid-workflow replays already-completed steps correctly
  * Workflow progress narration shows in the conversation on the default view, not only inside `/workflows`
  * Goals handle blocked work honestly: a goal denied by session policy ends with a clear final message naming what was blocked instead of empty output, and progress that was blocked resumes correctly when the goal continues
  * `muse exec` no longer exits with an error when the process reading its stderr goes away during shutdown
  * Finished shell commands clean up fully: releasing a captured terminal no longer injects a stray blank line into the command's output, and long sessions no longer accumulate runtime resources from completed commands
  * Session storage is more robust: listing sessions no longer intermittently fails with "session index unavailable: database is locked", and a full disk no longer crashes the app before it can restore your terminal and print the session id and resume command
  * Pastes into `!` shell mode stay literal — image file paths are no longer rewritten into `[Image #N]` attachments
  * Long assistant replies stay within the collapsed row cap while streaming, and `Ctrl+O` mid-stream no longer garbles the elided view
  * Tool rows in narrow terminals keep their expand hint instead of dropping it when the header runs out of room
  * `/settings` refreshes its rows when a side chat starts or returns, so the Reasoning effort row can't go stale and the highlight can't act on the wrong row
  * Messages parked in a side chat no longer linger in the main session's queued-messages panel after returning
  * After `/side`, `/status` and `/tasks` count only the visible session's work instead of leaking the other session's subagents and pending items
  * `/tasks` preview of a finished terminal shows the same status wording as its drawer row instead of "no output yet"
  * Keys pressed while the rewind loading screen is up are absorbed instead of leaking into the composer; `Esc` and `Ctrl-C` still cancel
  * Resuming a session by exact id warns when its declared predecessor session is missing from the store instead of resuming silently
  * A freshly launched session no longer vanishes from other terminals' resume pickers until it exits
  * `/stop` always renders a verdict — a background task that never confirms now reads as a failed stop instead of leaving `/stop` silent
  * `muse serve`: `session/list` includes sessions loaded on the answering host with fresh metadata so a new session appears immediately after `session/start`; session recency ignores internal bookkeeping writes, so crashed old sessions no longer jump above newer work; page cursors bind to the listing that minted them, and cursors from live streaming and durable reads share one space instead of being rejected as unknown; `session/setModel` acknowledges only after the change is durable; omitting `providerId` on `session/start` resolves to the host's composed provider; a brand-new session can no longer be pruned out from under its own start; and stopping the server with SIGTERM or SIGINT winds down cleanly, closing sessions durably instead of crashing them
  * `muse serve`: a rejected `session/resume` no longer leaves a stray view subscription; resuming with a cursor delivers pending approval and user-input requests instead of an empty list; live view updates re-arm after a `view/unsubscribe`; approval modes selected over the wire are honored for shell commands instead of being clamped; setting the model to the same provider no longer bricks a resumed session; subagent results recorded before a resume are readable again; follow-up turns spawned from a carried-forward `turn/steer` can be interrupted and steered; the `retryable` flag on `turn/completed` errors reflects the provider's real classification; reminder-spawned child tasks show their real lifecycle instead of appearing completed at spawn; and sessions started without a workspace root can still prompt via `request_user_input` when the client supports dialogs


  * Opening or resuming a long session is dramatically faster: startup work now scales with the size of the session log rather than multiplying by the number of turns
  * `item/readOutput` no longer scans the whole session per read — dramatically faster on long sessions
  * Re-attaching a live session view over `muse serve` is now constant-time, independent of how many events streamed since load


  * Added `muse mcp login <server>` and `muse mcp logout <server>`: OAuth 2.1 sign-in for remote MCP servers, in the browser or headless. Tokens are kept in the auth store and refreshed automatically, a login done in another terminal is picked up without a restart, and a startup or mid-session 401 now tells you the exact `muse mcp login` command to run. Set `mcp_oauth_dynamic_client_registration: false` to turn off automatic client registration
  * Markdown links render as clickable labels in terminals that support hyperlinks, with automatic fallback (including under tmux); exported transcripts keep the full URL, and links survive redraws and scrollback
  * `/theme` gains a Terminal background row: Left/Right cycles auto, light, and dark and re-derives the picker live, a notice appears when your choice contradicts what the terminal reported, Enter saves it as `tui.terminal_background`, and Esc reverts
  * The agent can check on and stop its own background work (workflows, subagents, and background commands) with the new `work_status` and `work_stop` tools, using the same work ids it is shown
  * Todo reminders are on by default: the model is nudged to create and update a todo list during complex multi-step work
  * Two new built-in skills, on by default: one has the agent ask about an unresolved product decision before committing to it, the other keeps a focused regression test with each bug fix or behavior change
  * Added a bundled Three.js skill (`/threejs`) with references for scenes, geometry, materials, lighting, textures, animation, loaders, shaders, post-processing, and interaction
  * Added a `PostToolUseFailure` hook that fires when a tool call fails or crashes
  * After a rewind or fork, the status bar warns while tasks from the original conversation are still running, and the new branch's transcript notes the background work that stayed behind
  * Press `s` in a workflow's detail view under `/workflows` to save the running workflow under a name so you can run it again
  * Programs driving a session can declare `capabilities.userInputDialogs` at `initialize`; sessions whose client can show a dialog get the ask-the-user tool, and a client that opts out has such calls rejected cleanly instead of hanging
  * Programs driving a session can read an item's stored tool output by reference with `item/readOutput`, and re-attach a live view with `view/subscribe` after `view/unsubscribe` on a still-loaded session, replaying the gap from a cursor


  * Memory, Skill, Todo, and Scope reminder child logs now default to **Memory only** , so a long session no longer accumulates one `subagent/<id>/session.jsonl` per model step. Choose **Saved** under TBH Reminders → Settings to keep writing them; Goal and Verify are unchanged
  * A forced `max` reasoning effort (`--reasoning-effort max`, settings, `/effort max`) is now sent to the model as-is on every model instead of being silently downgraded, so an unsupported value shows the provider's error; `max` is also accepted as a `reasoningEffort` on `turn/start` and `turn/steer` over the session protocol
  * The Scope reminder is on by default in sessions using muse-spark-1.2
  * Tuned the built-in instructions: the agent asks one grouped question before scaffolding when a request leaves a material product decision open, never claims a server is up without a fresh check, confirms decisive values (versions, config values, paths, counts) by a second route, surfaces degraded external causes in the deliverable itself, resolves which file a correction refers to before editing, and reports rather than refuses safety concerns about explicitly requested changes
  * The goal reminder no longer steers the agent toward faking, bypassing, or disabling a test to satisfy a goal; it names the honest blocker instead
  * Workflow scripts steer child agents to inherit the parent model unless a task clearly needs a different tier, and research children inspect the source and tests behind each claim instead of stopping after a fixed number of tool batches
  * The built-in `grill` skill now records each settled decision in your project docs and closes with a written scope contract (what is in and out of scope, and what done means); the separate `grill-and-record` skill was removed
  * The `plan` skill asks about open product preferences up front when you request a collaborative planning checkpoint, instead of leaving them as open questions at the end
  * The composer prompt uses a heavier `❯` glyph
  * `/new` and `/clear` prepare the new session before shutting down the old one, so both stay resumable if the process dies mid-restart; `/new` now clears the visible thread like `/clear`, both share one palette description, and quitting after keeping background tasks across them warns that those tasks will be stopped
  * `--disable-sandbox` no longer prints a startup notice on its own or changes your selected permission profile; startup warns that profile filesystem and network restrictions are not enforced for direct shell commands, and `/status` shows a Sandbox row when it was disabled at launch
  * Commands you run yourself with `!` (and `session/userShell` over `muse serve`) no longer trigger approval prompts, including for network access; hard policy denials still apply and stay visible
  * Tool calls that fail only because a path does not exist are shown quietly in a dimmed style instead of as loud errors
  * Tool cells with several attachments draw one continuous tree guide from the header to the last attachment, and wrapped continuations no longer land at column zero
  * The "Worked for" line also shows the local time the turn finished, e.g. `Worked for 1m 01s · 10:15 AM`
  * The Plan panel appears only while a run is active and hides while a prompt is waiting for your answer
  * When a session wakes for a peer message, the text it writes before calling a tool is folded into that tool row (expand with `ctrl+o`) instead of a separate transcript cell
  * Startup notices say exactly what was trimmed: a memory truncation names the file and the limit that fired, and a skill catalog over its size limit keeps every skill's name visible and reports how many entries were cut
  * `muse exec` prints once on stderr why subagent delegation is unavailable
  * Spawning a subagent whose definition (prompt, skills, memory) already exceeds the context budget is refused up front with a clear diagnostic instead of failing later
  * Resuming a session refuses with a named reason and remedy when the saved state cannot be trusted (identity mismatch, another live writer, unreadable state, unrebuildable history) instead of silently degrading
  * Resumed sessions describe the current sandbox and permission posture to the model instead of the posture recorded when the session was first started
  * The agent's subagent-tree status can page through completed history, oldest first
  * `--worktree` sessions remove their Git worktree on close when it is clean and its commits are already on the default remote; unique or unproven work is kept
  * Sessions you open and quit before sending anything no longer linger in the resume list or on disk, including zero-turn `muse serve` sessions whose owner process died
  * Removed the confusing "model … not in catalog — using assumed limits" notice at startup
  * In `/workflows`, press `f` inside a workflow's agent view to filter agent cards by label; the phase drill-down filter is offered only while agents are live and clears itself when the last one finishes
  * A turn that fails because no usable credential is available ends with a distinct `authRequired` error over the session protocol and in the SDKs, instead of a generic model error
  * SDK: `apply()` session-state outcomes are deeply read-only, and the `DeepReadonly` type is exported
  * Shell output containing invalid UTF-8 now notes how many bytes were replaced instead of being rewritten silently
  * Selecting the `max` reasoning effort in the Effort drawer plays a gold activation animation, and the gold prompt and rail stay settled across model switches


  * **Security:** Closed a gap where `rm -fr`, `rm --force`, and wrapper-nested variants slipped past the dangerous-command check that guards destructive shell commands
  * **Security:** Model-authored subagent names and objectives, text read back from an external editor, and provider error messages are stripped of terminal control sequences before they reach the terminal or the session log; provider errors are also scrubbed of credentials
  * Sending an image with no text no longer makes every later message in the session fail with "Message not sent", including after resume
  * New prompts are no longer rejected after a restart when the session's replay evidence is missing or unreadable, and "Message not sent — projection failed" no longer follows a turn that ran several tools at once and had its results cleared
  * A background delivery whose submission keeps failing no longer retries forever or starves your own messages ("Message not sent — runtime admission timed out"): retries are single-flight and a poison item is quarantined after three failures
  * Sessions whose log can no longer be fully replayed, whose checkpoint records a wrong message count, or whose saved runtime snapshot is invalid now resume from the last valid checkpoint or a safe reopen instead of failing to open
  * Resuming after a checkpoint no longer fails on the next turn, leaves a gap that breaks the next checkpoint, or fails on the first write after a compaction had already summarized a superseded marker
  * Resuming no longer aborts when one subagent's log is unreadable, drops the answer the agent gave after a retried turn, shows an interrupted MCP call as completed, or loses a running workflow's agent tree after a compaction
  * A resume that fails before it is ready no longer writes partial records to the session log, and a resume forced to fall back after an invalid checkpoint recovers with a single recovery checkpoint
  * Reminder-agent logs that end in a blank line no longer fail to replay on resume
  * The session list refresh no longer races sessions that are still being written, and keeps a session's cached title and details when its lock cannot be opened instead of showing an "unreadable" placeholder
  * The `--resume` picker stays responsive while sessions are still being discovered on a cold start, and resuming from it or after a session-in-use notice shows startup progress instead of a blank pane
  * Resume and `muse export` report a permission-blocked session directory as unreadable, with a `chmod` remedy, instead of claiming the session has no saved log
  * Running `resume` without a terminal now points to the headless remedy (`exec --session-id <uuid>`), and the export picker names its real `--last` and `--session` flags
  * `muse exec --resume` works for sessions created with `--worktree`, records the crash before adopting a crashed session, and `muse exec --no-session-log` starts when subagent delegation is enabled
  * Nested subagents (a subagent's own subagents) now open their session logs, write their control records, and recover in the right place across restarts, so their results survive a resume and are not duplicated
  * Subagent results no longer point at the wrong transcript when several subagents run at once; interrupting a subagent before its first model call takes effect immediately; waiting on a worktree-isolated subagent after cancelling it no longer errors; reading a subagent's transcript works after its log crosses a checkpoint; and messages a subagent rejects are recorded with the reason
  * The subagent panel keeps a Finished marker that arrives out of order, shows the selected subagent's own activity while it waits on the model, expires a finished row you parked the cursor on, names agents by label in steering acknowledgments, keeps its place when paging a completed transcript after a status refresh, and counts each subagent's tokens the same way `/usage` does
  * An invalid `subagent_type` value, or a default subagent definition that fails to load, now gets a rejection naming the real cause instead of a generic argument or selection error
  * The task inventory shown for a child conversation lists only that conversation's workflows, subagents, and terminals instead of the parent's
  * Paused workflows survive: cancelling a turn no longer marks a paused workflow cancelled, and a paused workflow keeps its owner, children, capacity slot, completion state, and resume handoff across `--resume`
  * Workflow children report reliably: a child that fails shows its final status live, a finished child stays finished, cancelled children show no error receipt, follow-up subagent results reach the workflow, results are no longer held back behind a long main turn, messages sent to a child before it is live are queued instead of rejected, children woken after a restart no longer stall on reminders, and children keep their memory tools after recovery
  * Quitting cleanly while a workflow still has live child work leaves that work recoverable on the next launch, the same as after a crash
  * Subagents spawned by a workflow child no longer clutter the main transcript with spawn and finish rows
  * Steering a running turn no longer drops Workflow mode when the steer lands as a fresh turn
  * `/workflows` shows a short run id next to unnamed workflows so identical-looking rows can be told apart
  * Saving a named workflow no longer overwrites a file a concurrent save just wrote, cleans up its staging file on failure, and names the target path in the error
  * On Linux, workflow script syntax errors report the real message and source line, keep `--json` output clean, and scripts whose default export is an expression are detected correctly
  * Goal controls accepted in the final moments of a turn, or just before a cancelled turn restarted, are no longer left queued; interrupting a run with an active goal reliably shows the goal-paused notice; Esc stops the turn even when goal storage is unavailable; goals closed automatically when a run ends are recorded and announced; and a rolled-back fork no longer leaves goal store files behind
  * Rewinding to a point mid-conversation works again; rewind branches from the exact point you chose; a window holding a queued steer or an in-flight run no longer fails after you confirm; sessions compacted mid-turn can be rewound; and a finished task whose result is still being delivered no longer counts as active work
  * `/side` no longer fails on a session compacted after its checkpoint, on a log with only bookkeeping records since the last checkpoint, or when resuming a side chat created on an earlier day; a prompt sent right after returning from `/side` is queued instead of rejected as busy
  * `session/fork` preserves the source turn and item identities, accepts the source session's real turn ids as the cut point, reports the child's own turn count, and forked sessions over `muse serve` start their MCP servers instead of failing with "MCP startup audit failed"
  * Failed turns no longer count as phantom turns in session listings, reads, resumes, and rewinds
  * Manual `/compact` summarizes with the model you switched to via `/model` instead of the launch-time model
  * `/new` and `/clear` no longer break every following turn with "MCP startup audit failed" when MCP servers are configured, and `/clear` refuses to start a new session when the session log cannot be retained instead of minting one that would lose history
  * Enabling or disabling a skill now takes effect on background and reminder-driven turns immediately, not only on your next prompt
  * Re-running `/skills import` reports already-imported skills as skipped instead of counting them again (`--dry-run` shows the same rows); a project copy of a bundled skill with identical content is no longer listed twice; and a skill whose manifest cannot be read reports the real filesystem error
  * The skill reminder no longer fires in sessions where the `read_skill` tool is unavailable
  * One mistyped entry under `skills.activation.projects` or `hooks.state` no longer discards the rest of the map (a startup warning names the bad key); settings and credential writes follow a symlinked config file instead of replacing the link; and a rules directory that cannot be searched is reported by name with a remedy
  * `PostCompact` hooks fire exactly once for background compactions adopted after a turn ends; a `PostLLMCall` hook that keeps returning `additionalContext` stops re-driving the turn after 8 continuations; and hook trust and enable state no longer collide between argv-style hooks whose arguments join to the same string
  * MCP tool calls keep their server attribution through live refreshes and after closing a rewind overlay; the per-server `tool_timeout_sec` setting applies to tool calls, resource reads, and prompt fetches on both transports; and a server that requires an OAuth sign-in says so at startup, with HTTP 403 reported as an authentication failure instead of a generic initialization error
  * Interrupting a running `bash` command returns the output it had already produced; a background command's exit status is shown once; input sent to a non-interactive background command points at `terminate`; starting a second `!` command while one is running names the running command and keeps your draft; and denied `!` commands report output truncation correctly
  * Search results in JSON mode return invalid-UTF-8 lines as base64 `bytes` instead of silently rewriting them
  * Runaway loops that repeat the identical command with identical output are stopped even when compactions happen mid-loop
  * Cron jobs created during a fresh `muse exec` run are bound to that session; queued cron wake-ups are no longer lost when a session is resumed after a compaction; and `muse serve` sessions expose the scheduled-task and goal tools that were advertised but never reached the model
  * `muse exec` text output no longer loses the answer when a background wake starts a second run; `exec` no longer hangs on a protected write it cannot get approved; `--max-tool-output-bytes` rejects values below the readable floor (`0` disables the cap); and a failed model-catalog fetch is no longer retried a second time on a cold cache
  * Startup no longer fails when the temp directory is unusable (it warns and continues); on Linux the startup warning about a missing system `bwrap` is gone; and `muse init` no longer hangs on a package manifest that is a FIFO
  * Meta Model API requests that fail with HTTP 402 are not retried, and retry status reads in plain words, e.g. `rate limited (HTTP 429) · retrying in 60s · attempt 2/10`; a transient token-refresh failure during `web_search` is reported as a connection problem instead of an authentication failure
  * Ctrl-B and Ctrl-D edit text when the draft is non-empty and the exit hint follows remapped keys; fast-typed or terminal-buffered text no longer arrives out of order around character-form shortcuts or Tab; cutting a large paste with Ctrl-W and yanking it back restores the content; the cursor no longer drifts after Indic spacing-mark clusters; and an image path in the middle of a sentence stays as text
  * Typing no longer stalls right after resuming a long session; idle sessions no longer churn CPU after a turn ends and the terminal cursor blinks again; and opening or answering an ask-question prompt no longer blanks and redraws the whole terminal
  * Collapsed read and search summaries always show the `ctrl+o` hint; wrapped lines no longer tear emoji sequences or overflow the pane; narrow panes keep the state cell and timer visible for long task labels; the live-follow view for a background command uses the full pane width; an external tool's failure details render once; and tool rows rejected for bad arguments switch to `rejected` promptly
  * Run failures caused by step limits, configuration, environment, or workflow launch errors no longer carry a misleading `model failed` prefix; the context-usage notice no longer reports almost nothing remaining on an implausible token count; and the notice shown when resuming a session that did not shut down cleanly no longer tells you to run `reset`
  * `--worktree` sessions no longer fail intermittently when several sessions create worktrees in the same repository at once, and resuming one no longer hits a worktree collision after an earlier removal was interrupted
  * `muse export --out` writes to a temporary sibling and renames it into place, so a failed export never truncates an existing file
  * Pending approvals no longer flash into the approval list while the automated reviewer is still deciding
  * `@muse-code/sdk` bundles its protocol type declarations, so consumers typecheck with `skipLibCheck` off; `Item.turnId` is typed as nullable to match what the server sends
  * `muse serve`: protected-write approvals wait for the subscribed client's `approval/decide` instead of aborting right after prompting; `session/resume` re-issues pending approval and user-input requests so a reconnecting client can answer them after a crash; a resume with a cursor no longer lets a live event reach the client before the replayed suffix; and views restored after a restart match the live view when a reply was still streaming at checkpoint time
  * `muse serve`: `session/list`, `session/read`, and `session/resume` report `running` and the active `turnId` while a turn is in flight; a session whose cached view history is unreadable reports history as unavailable instead of failing every read; failed, cancelled, and timed-out tool calls include the tool's final output; `session/start` ignores unknown keys inside `config` instead of failing; rejected `userShell` commands are settled durably so an identical retry gets the original answer; and a queued follow-up left stranded when the connection closed mid-admission is no longer executed on the next load
  * Scheduled (cron) deliveries run as one bounded turn: the end-of-turn goal reminder no longer fires on a scheduled run, which had kept a single delivery looping through phantom ticks every few seconds
  * A `muse serve` host that started logged out now picks up a later device-code login on the next session start, resume, or fork instead of answering "auth required" until the host restarts


  * `view/page` on long sessions is dramatically faster over `muse serve`: page reads are linear in session size and repeat pages on a loaded session are served from cache
  * Faster startup and resume: multi-megabyte checkpoint lines are read in linear time, session-index housekeeping and crash-recovery scans run after the prompt is ready, the trust store is read once per launch, a turn submitted into a resumed session no longer replays history older than the last compaction, and `session/resume` over `muse serve` loads from the latest checkpoint instead of replaying the whole log
  * Rewind evaluates and applies from an in-memory window of the current conversation (back to the latest compaction checkpoint) instead of re-reading the session log, so the picker opens faster in long sessions


Also delivered in 1.0.x patches: the `tui.terminal_background` setting (`auto`, `light`, or `dark`); `muse serve` sessions expose the same `bash` tools as `muse exec`, `model/list` lists only the models a session can route to, `session/resume` from a cursor delivers the retained events after it, an oversized `session/start` workspace path is refused and `session/list` pages large listings, `initialize` rejects a malformed `clientInfo.name`, and `muse serve` exits with code 3 when settings or credentials cannot be loaded; forking carries compacted permission state into the fork; forked and side sessions show their real creation time instead of 1970; web search reads compressed responses; logging out clears the cached feature configuration; the skill reminder is active again in default `muse exec` runs and no longer repeats its loaded notice; the blocking verify reminder header reads "Double checking"; resume tolerates a blank line in the session log; checkpoint and explicit saves no longer stall behind background flushing; memory writes survive a stale temp file left by a crash; subagent results and goal reminders arrive as developer context; the search tool routes filename lookups to `glob`; Esc exits input-history browsing and restores your draft; `/resume` inside the app shows startup progress instead of a frozen screen; the `/tasks` drawer lists only the visible session's tasks; a retried `turn/interrupt` after a restart no longer records a duplicate rejection; and two security fixes: on-request approval mode requires approval when shell arguments cannot be fully parsed, and provider error messages no longer include the credential that failed.
  * Rewind the conversation with a double Esc: pick an earlier point, confirm before anything is undone, and only safe rewind points are offered
  * Automatic approval pre-screening: a model-based reviewer clears tool requests it judges safe, so you see fewer prompts. Anything it doesn't clear still comes to you, and it can be disabled
  * When the sandbox blocks a command, the agent can ask for a one-time approval to run that exact command outside it
  * Added a "Review plan" action to step through long plans that overflow the panel
  * Added `muse config` to validate enterprise-managed configuration documents
  * Added a built-in skill for setting up isolated Python environments
  * Added a built-in skill for handing off and verifying browser apps the agent builds
  * Hook commands now receive a selected set of environment variables
  * The input box can show a short contextual hint after a turn finishes


  * Approval dialogs wait for a pause in your typing before appearing, so they stop stealing keystrokes mid-sentence
  * Permission decisions are retained in the session log and restored on resume
  * The resume picker surfaces sessions that were previously hidden
  * `--model` accepts any model id; unknown ids use sensible assumed metadata instead of being rejected
  * Settings accept the standard `mcpServers` key, matching the common ecosystem format
  * MCP configuration across multiple files and scopes merges consistently
  * Clearer diagnostics when an MCP server fails to start, reported once instead of pinned in the interface
  * Optional MCP servers that fail at startup no longer spam the transcript
  * You can see which of your hooks are running in the live activity area
  * Messages sent as a turn finishes are delivered together in one follow-up turn
  * Text typed as part of a rewind is kept and restored
  * The agent can ask longer questions, up to 500 characters
  * The Write tool flags when a new file nearly duplicates an existing one
  * Sessions at `ultra` reasoning effort default to maximum parallel-agent capacity unless you set a limit
  * Session export stitches in subagent transcripts that finish independently
  * Redesigned `/status` as a cleaner summary card
  * `/usage` and `/models` label costs explicitly as USD
  * Skill slash commands are highlighted while you type
  * Tables stay narrow enough to read in a terminal
  * The bundled plan skill researches sources first and presents the plan for review before starting work
  * Rewrote the built-in plan, doctor, and source-control skills with clearer guidance
  * The design skill reliably engages before the assistant writes visual web frontend code
  * Within a session, the agent remembers which skills it already read and avoids redundant re-reads
  * Skills with aliases appear once under their canonical name
  * `skills import --from` errors now list the accepted values


  * **Security:** a malicious repository's git configuration can no longer run arbitrary commands
  * **Security:** git commands on your repos ignore repo-configured hooks, so a malicious repo can't run code through them
  * **Security:** skill text containing hidden terminal-control characters is rejected, preventing display spoofing
  * **Security:** Linux sandboxed commands can no longer reach host services through Unix-domain sockets
  * **Security:** a folder carrying both Mercurial and Sapling metadata is no longer probed for repository status
  * Fixed a crash when resuming a session whose background agent run couldn't be re-read
  * Fixed a panic when piping output into commands such as `head`
  * Fixed a crash on non-UTF-8 command-line arguments
  * Partial model responses cut off mid-stream are kept and marked incomplete instead of lost
  * Model calls fail fast with a clear status when the network is down, instead of hanging through silent retries
  * The working indicator and retry countdown stay visible when a response drops mid-stream
  * Streamed answer text no longer appears in the wrong place before the response type is known
  * HTTP and HTTPS proxy environment variables are respected for all network traffic
  * Keystrokes are no longer lost while an approval decision is submitting
  * Multi-line pasted text stays together, including in terminals without bracketed-paste support
  * Fixed shifted keys being misread in older VS Code terminals
  * Prompts typed in quick succession while a run starts are accepted instead of dropped
  * Prompts appear in the transcript as soon as you submit them, even while the run is still starting
  * Ctrl-C withdraws queued messages that hadn't started yet
  * A steering message you already sent is no longer lost when you retract the turn
  * Retracting a turn just after a steering message went through no longer freezes the interface
  * Prompts entered when forking a session run in the forked session, not the original
  * Esc interrupts the end-of-turn reminder wait instead of appearing to hang
  * Tools no longer time out while waiting for you to answer an approval prompt
  * Resume restores permission prompts that were still awaiting an answer
  * Resumed sessions keep the approval mode you chose
  * Permission prompts stay visible when the side panel refreshes
  * Denying a network permission request now tells the agent and shows in the transcript
  * The automatic permission reviewer is more predictable, with consistent verdicts, retry caps, and timeouts
  * `/compact` compacts the session's real working set, including after forks and side chats
  * `/compact` runs in the background instead of blocking the session
  * Branching into a side chat after a restart no longer breaks conversation history
  * Resume replays subagent activity recorded in the parent session log, with the original identity
  * Resumed sessions keep subagent lifecycle events in their original order
  * Output from background subagents started before a resume is replayed instead of disappearing
  * Subagent results that finished before you pressed Esc are preserved instead of disappearing with the cancelled turn
  * Long-running background subagents reliably deliver their final answer
  * Input submitted just before the app stops is no longer stranded on resume
  * Resume no longer writes checkpoints from a half-replayed log, or breaks on expected gaps in the checkpoint log
  * Resume no longer risks adopting the wrong `/compact` result during recovery
  * Manual `/compact` runs are recorded durably and survive restarts
  * A log truncated mid-write no longer restores a partially written permission record
  * Session goals are restored with working controls after a kill and resume, and usage totals stay correct when a goal is replaced
  * Resumed session goals restore their usage totals instead of failing to resume
  * Session goals pause when successive turns stop making progress, instead of looping indefinitely
  * Exported sessions keep the full record of permission prompts and decisions
  * Sessions get a proper end record on normal exit, keeping history and resume listings accurate
  * Closing or losing your terminal is no longer misreported as a crash
  * Starting two sessions at the same moment no longer fails to open the local session store on a first run
  * Starting from a missing or unreadable folder fails immediately with a clear error
  * A prompt passed at startup is no longer occasionally captured as blank
  * Fixed a race at run start that could leave the session in a confused launch state
  * Headless runs pass your prompt text through unmodified by default
  * A `!` shell command whose process dies unexpectedly settles cleanly instead of leaving the session stuck
  * Background processes are cleaned up more reliably when a session exits
  * The agent gets correct guidance for backgrounding commands from the shell tool on macOS
  * Stopping a background task no longer hangs when two stop requests race
  * Background reminder checks are tied to their own run, so no activity lingers after it ends
  * Headless runs no longer hang after finishing because an older reminder task is still open
  * Background command and task ids are globally unique and time-ordered
  * Scheduled tasks with a timezone problem warn once instead of every tick
  * A corrupt scheduled-task database now warns at startup and identifies where the quarantined data was retained
  * A failed subagent launch no longer permanently consumes a capacity slot
  * Subagents that finish without a result show a proper final state
  * Notes typed in a subagent's view reach the running subagent
  * Subagent worktrees whose ownership can't be proven after a crash are quarantined instead of wrongly cleaned up
  * Status lines for cancelled and waiting agents show the agent name instead of a raw UUID
  * Messages with pasted images sent while the agent is busy arrive in order
  * Pasting an image alongside a pending rewind routes correctly
  * Hook output starting with a UTF-8 BOM has its allow or deny decision honored
  * Project hooks take effect as soon as you trust a folder, without a restart
  * Hooks triggered by `!` shell commands are durably recorded and survive resume and export
  * Structured JSON output from file hooks is preserved instead of flattened
  * Rejected hook output produces a bounded, readable diagnostic
  * Shell approval prompts keep the command's original line breaks
  * Invalid todo-list tool arguments produce a proper structured error
  * A malformed skill on or off value in settings is ignored gracefully instead of breaking loading
  * Prompt hints only suggest commands that exist in your session
  * A symlinked user config directory no longer breaks loading of project and built-in agent definitions
  * Fixed a settings file lock held longer than needed, which could block later writes
  * Ctrl-L clears the screen without redraw artifacts
  * `/help` shows the full shortcut list in an 80×24 terminal
  * Fixed a wildly wrong elapsed time in the activity row after reattaching to a session
  * The task panel no longer glitches while old checkpoints are retired
  * The `ultra` reasoning-effort display and activation animation no longer pop, flicker, or dim
  * On Linux, the command sandbox is selected once at startup so behavior stays consistent for the session
  * The built-in doctor skill's session-evidence collection and redaction work correctly again


  * Faster startup with a large skill catalog, and an accurate count of skills dropped from the catalog
  * Git operations for isolated subagent worktrees no longer block the agent runtime


Also delivered in 0.1.x patches: attaching the session recording when reporting a bug as well as a bad result; correct truecolor detection for Ghostty over SSH; reliable replay of terminal command output in long sessions; subagent results shown once with the correct outcome; and a rollback of a built-in instruction change that had regressed answer quality.
  * Launch version


