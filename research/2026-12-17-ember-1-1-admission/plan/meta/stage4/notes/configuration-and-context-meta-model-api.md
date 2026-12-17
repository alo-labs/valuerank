---
title: Configuration and context - Meta Model API
id: configuration-and-context-meta-model-api
tags:
- muse-ember-allowance-8ed42b
created: '2026-12-17T06:19:41.897347Z'
source: https://dev.meta.ai/docs/muse-code/configuration
source_domain: dev.meta.ai
fetched_at: '2026-12-17T06:19:41.780176Z'
fetch_provider: crawl4ai
status: draft
type: note
tier: ground_truth
content_type: docs
deprecated: false
---

[Skip to content](https://dev.meta.ai/docs/muse-code/configuration#kadabra-shell-main)
# [Configuration and context](https://dev.meta.ai/docs/muse-code/configuration#configuration-and-context)
Set Muse Code up once for your machine and once per project, and give the agent the durable project knowledge it needs. This way, you don't repeat yourself every session. User settings live in a JSON file. Project instructions and memory travel with the repository.
## [The settings file](https://dev.meta.ai/docs/muse-code/configuration#settings-file)
User settings live at `~/.config/muse/settings.json`, or at `$XDG_CONFIG_HOME/muse/settings.json` when `XDG_CONFIG_HOME` is set. The file holds:
  * model defaults
  * terminal-UI preferences, including [voice](https://dev.meta.ai/docs/muse-code/interactive#voice), [reasoning display](https://dev.meta.ai/docs/muse-code/interactive#reasoning), and the terminal theme (`tui.terminal_background`, set with `/theme`)
  * the default [permission profile](https://dev.meta.ai/docs/muse-code/permissions#profiles) (`permissions.default_profile`)
  * tool configuration, including [workflow selection](https://dev.meta.ai/docs/muse-code/workflows#configure) and [session messaging](https://dev.meta.ai/docs/muse-code/session-messaging#configure)
  *   * a first-class `hooks` block, plus a `managed_hooks_path` pointer (see [hooks](https://dev.meta.ai/docs/muse-code/extending#hooks))
  * a `runtime_capabilities` map that toggles capabilities such as the [observer agents](https://dev.meta.ai/docs/muse-code/extending#observer-agents)
  * telemetry options


To [use Muse models from your cloud provider](https://dev.meta.ai/docs/muse-code/cloud-providers), keep a second settings file in a directory of its own.
To delete saved sessions you haven't opened for a while, set `session_retention_days` to a number of days. Leave it unset to keep sessions forever. Retention works on macOS and Linux only for now. To set it for a single run, pass `-c session_retention_days=N`.
schema_version must be 1
`settings.json` must set `"schema_version": 1`. A file that omits that key fails every command at startup with `malformed settings file`. An unrecognized value fails with `unsupported settings schema version`. A **missing** file is fine, because Muse Code applies defaults. Create the file only when you have something to set, and always include `"schema_version": 1`.
Enterprise administrators can validate a managed configuration document with `muse config validate --plane <defaults|policy> --file <path>`, or check the active managed configuration with `muse config status`.
## [Control what Muse Code sends to Meta](https://dev.meta.ai/docs/muse-code/configuration#data-controls)
Besides its model requests, Muse Code can send data to Meta through web search, telemetry and feedback reports. Each one has a setting in `settings.json`:  
| Feature  | Setting  | Default  | To turn it off  |  
| --- | --- | --- | --- |  
| Web search  | `tools.web_search.mode`  | `"client"`  | `"off"`  |  
| Web fetch  | `tools.web_fetch.enabled`  | `false`  |  
| Telemetry  | `telemetry.enabled`  | On  | `false`  |  
|  `/feedback` and `/bug`  | `tui.feedback_enabled`  | `false`  |  
| `contributor_mode_enabled`  | On for subscriptions  | `false`  |  
This file turns all of them off:

```



  "schema_version": 1,


  "tools": {


    "web_search": { "mode": "off" },


    "web_fetch": { "enabled": false }



  "telemetry": { "enabled": false },


  "tui": { "feedback_enabled": false },


  "contributor_mode_enabled": false



```

Copy code
  * **Web search** has three modes:
    * `client`, the default: Muse Code sends each search query to Meta's Muse Code search service, separately from the model request.
    * `hosted`: the search runs inside the model request on Meta Model API.
    * `off`: no web search. This also turns off web fetch.
You can also cycle the mode in `/settings` under **Web search** , or set `MUSE_WEB_SEARCH_MODE` to `client`, `hosted` or `off` for one run. A session keeps the mode it started with, so a change applies to new sessions.
  * **Web fetch** lets the model read web pages. Turn it off in `/settings` under **Web fetch** , or with `tools.web_fetch.enabled`. To remove both web search and web fetch for one run, set `MUSE_ENABLE_WEB_TOOLS=0`.
  * **Telemetry** sends usage events to Meta. You can't turn it off in `/settings`, so set `telemetry.enabled` to `false` in the file.
  * **Feedback reports** from `/feedback` and `/bug` list what they'll include before anything is sent. Nothing leaves your computer until you confirm. Bug and bad-result reports can attach a redacted record of the whole session. Set `tui.feedback_enabled` to `false` to turn off both commands.


If `settings.json` is missing, Muse Code uses the defaults, so web search, web fetch and telemetry are on. Put the file on every computer and CI runner that should run with them off.
## [Project instructions with AGENTS.md](https://dev.meta.ai/docs/muse-code/configuration#agents-md)
`muse init` seeds your project's agent rules. It writes a single `AGENTS.md` into the current directory. It creates no other files, and does **not** change `settings.json`:

```

muse init            # write AGENTS.md in the current directory


muse init --dry-run  # show what it would write, change nothing

```

Copy code
Without `--force`, it stops if `AGENTS.md` already exists. With `--force`, it overwrites the file completely, so save any existing content first.
**How Muse Code loads instruction files.** From your workspace root, Muse Code walks up to the nearest `.git` boundary. At each directory level, it checks `AGENTS.md`, `CLAUDE.md`, `.agents/AGENTS.md`, then `.claude/CLAUDE.md`; the first existing file in that order wins for that level. Precedence when guidance conflicts:
  * **Project rules win over user rules.**
  * Among project files, the **deeper file wins** over a shallower one.


Your machine-wide user rules always load. **Project rules load only after you[ trust the workspace](https://dev.meta.ai/docs/muse-code/permissions#trust-scopes).** On an untrusted checkout, Muse Code ignores project `AGENTS.md` and `CLAUDE.md` until you trust it.
Conservative by default
Muse Code is designed to follow these files, but it stays conservative about your repository by default: it won't commit, amend, or push your work unless you ask it to in the session, it keeps scratch files outside your checkout, and it reverts incidental edits it didn't need. The end of a task is not a request to commit.
## [Select a model](https://dev.meta.ai/docs/muse-code/configuration#model)
The default model is `muse-spark-1.2`. Override it per run with `--model`, or switch mid-session with the `/models` slash command:

```

muse --model muse-spark-1.2

```

Copy code
## [Set reasoning effort](https://dev.meta.ai/docs/muse-code/configuration#reasoning-effort)
`--reasoning-effort` trades latency for depth: `none`, `minimal`, `low`, `medium`, `high` (default), `xhigh`, `max`, `ultra`. Change it mid-session with `/effort`.

```

muse --reasoning-effort medium

```

Copy code
Premium reasoning levels
`xhigh` is an optional premium-precision level, and `max` is the deepest reasoning level — extended reasoning beyond `xhigh`. Muse Code offers `max` in both Standard and Contributor mode. `ultra` is a client-side setting that maps to each provider's highest supported reasoning level and can make Muse Code delegate more aggressively; where a provider doesn't support it, a request for `ultra` runs at `xhigh`. The Meta provider does not accept `none`; other providers can support it.
## [Launch flags](https://dev.meta.ai/docs/muse-code/configuration#flags)
Muse Code has two launch surfaces with **separate** flag sets: the interactive TUI (`muse …`) and headless (`muse exec …`). Some flags exist on only one.
Common to both:
  * **`--model <id>`**,**`--reasoning-effort <level>`**: model and reasoning depth.
  * **`--sandbox-network <mode>`**,**`--disable-sandbox`**,**`--disable-approval`**,**`--yolo`**,**`--trust-workspace`**:[ permissions and sandbox](https://dev.meta.ai/docs/muse-code/permissions).
  * **`--approval-mode <mode>`**,**`--approval-judge <on|off>`**: tune[ approvals](https://dev.meta.ai/docs/muse-code/permissions#approval-modes).
  * **`--subagent-worktree-isolation`**: compatibility flag. Isolation is requested per[ subagent](https://dev.meta.ai/docs/muse-code/extending#multi-agent); the flag does not isolate every child.
  * **`--workspace <path>`**: root policy-gated workspace tools at a path.
  * **`--no-session-log`**: don't retain the[ session](https://dev.meta.ai/docs/muse-code/interactive#session-model) event log.
  * **`--contributor-mode <on|off>`**: turn[ Contributor mode](https://dev.meta.ai/docs/muse-code/subscriptions#turn-contributor-mode-on-or-off) on or off for this run only, without changing your saved setting.


Headless only (`muse exec …`):
  * **`--json`**(emit JSONL events),**`--prompt-file <path>`**(read the prompt from a file),**`--max-model-steps <n>`**(cap the run).


`muse exec` accepts both approval flags. They configure the policy before the run starts. A headless run has no interactive UI for answering a human approval prompt, so choose a policy that can complete unattended or expect the held action to remain unresolved.
Both `muse --no-session-log` and `muse exec --no-session-log` run without retained session state, which [disables resume and the other retained-session features](https://dev.meta.ai/docs/muse-code/interactive#session-model). Generated inline workflow scripts then use process-lifetime temporary storage, which cannot support retained recovery.
## [Debug provider calls](https://dev.meta.ai/docs/muse-code/configuration#transport-trace)
Set `MUSE_TRANSPORT_TRACE=1` to print raw provider request and response lines to stderr while debugging model calls. Credentials are scrubbed from the output.
## [Local memory](https://dev.meta.ai/docs/muse-code/configuration#local-memory)
Memory is Markdown you keep for the agent, so it recalls durable facts on its own. There are three scopes:
  * **Personal project memory** (the default): stored on your machine outside the repo, private to you, scoped to this project.
  * **Project memory** : committed to the repo under `<repo>/.agents/memory/`, shared with everyone who clones it.
  * **Personal memory** : your machine-wide notes, across all projects.


Keep an index in `MEMORY.md` and one Markdown file per topic:

```

.agents/memory/


├── MEMORY.md        # index: one line per topic file


└── deploy.md        # a durable note the agent should know

```

Copy code
Put durable, project-specific facts here: deployment procedures, the reason a workaround exists, a service's unusual behavior. Facts the agent could get wrong from general knowledge alone are the ones worth recording.
Memory loads in untrusted workspaces
Muse Code reads committed project memory into the model's context even in an **untrusted** workspace. Skills, rules, and hooks differ: they load only after you trust it. Treat a repo's `MEMORY.md` as a prompt-injection surface, and review it on checkouts you don't control.
## [How the agent recalls memory](https://dev.meta.ai/docs/muse-code/configuration#recall)
At the start of a session, Muse Code injects an _index_ of your memory: `MEMORY.md` plus a list of the other Markdown files (their paths, not their contents), up to 48 files. The agent reads individual files on demand, and a [background observer](https://dev.meta.ai/docs/muse-code/extending#observer-agents) can insert a relevant note into a turn before the agent answers.
  * Save repeatable multi-agent orchestration as [workflows](https://dev.meta.ai/docs/muse-code/workflows#save).
  * Package reusable instructions and tools as [skills](https://dev.meta.ai/docs/muse-code/extending#skills) the agent can load on demand.
  * Lock down what the agent can do in [permissions and safety](https://dev.meta.ai/docs/muse-code/permissions).


