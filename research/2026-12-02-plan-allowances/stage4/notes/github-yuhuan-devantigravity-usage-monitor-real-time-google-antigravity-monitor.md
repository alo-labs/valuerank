---
title: 'GitHub - yuhuan-dev/antigravity-usage-monitor: Real-time Google Antigravity
  monitor for token usage, context windows, quotas, generation speed (TPS), TTFT and
  subagent analytics. · GitHub'
id: github-yuhuan-devantigravity-usage-monitor-real-time-google-antigravity-monitor
tags:
- plan-allowance-model-evidence-e73309
created: '2026-12-02T15:11:57.659202Z'
updated: '2026-12-02T16:36:00.508175Z'
source: https://github.com/yuhuan-dev/antigravity-usage-monitor
source_domain: github.com
fetched_at: '2026-12-02T15:11:57.451230Z'
fetch_provider: crawl4ai
status: review
type: note
tier: ground_truth
content_type: code
deprecated: false
summary: You signed in with another tab or window. Reload to refresh your session.
  You signed out in another tab or window. Re...
utility_score: 10.0
---

[Skip to content](https://github.com/yuhuan-dev/antigravity-usage-monitor#start-of-content)
You signed in with another tab or window. [Reload](https://github.com/yuhuan-dev/antigravity-usage-monitor) to refresh your session. You signed out in another tab or window. [Reload](https://github.com/yuhuan-dev/antigravity-usage-monitor) to refresh your session. You switched accounts on another tab or window. [Reload](https://github.com/yuhuan-dev/antigravity-usage-monitor) to refresh your session. Dismiss alert
[**47** Branches](https://github.com/yuhuan-dev/antigravity-usage-monitor/branches)[](https://github.com/yuhuan-dev/antigravity-usage-monitor/tags)
Go to file
Open more actions menu
## Latest commit
[Merge pull request](https://github.com/yuhuan-dev/antigravity-usage-monitor/commit/4431e57c245d8521bdab0b6cdd746abb7bfcf342) [#87](https://github.com/yuhuan-dev/antigravity-usage-monitor/pull/87) [from yuhuan-dev/release/v1.5.8](https://github.com/yuhuan-dev/antigravity-usage-monitor/commit/4431e57c245d8521bdab0b6cdd746abb7bfcf342)
Open commit detailssuccess
Nov 29, 2026
[4431e57](https://github.com/yuhuan-dev/antigravity-usage-monitor/commit/4431e57c245d8521bdab0b6cdd746abb7bfcf342) · Nov 29, 2026
## History
[306 Commits](https://github.com/yuhuan-dev/antigravity-usage-monitor/commits/main/)
Open commit details
306 Commits
## Folders and files  
| Name  | Name  | Last commit message  | Last commit date  |  
| --- | --- | --- | --- |  
|   |   | [ci: add cross-platform GitHub Actions test matrix and OS smoke tests](https://github.com/yuhuan-dev/antigravity-usage-monitor/commit/638ab65d6e12c4715ac9129729c2d106e67437d3 "ci: add cross-platform GitHub Actions test matrix and OS smoke tests

- Run the panel test suite and host-i18n pack check on ubuntu-latest, macos-latest, and windows-latest \(push, PR, and manual dispatch\).
- Add os-native-smoke.test.mjs to verify sh/zsh stdin probing, macOS BSD ps/awk bundle detection and .app wrapper lifecycle, and Linux symlinked /proc/exe resolution on real CI runners.")  | Nov 25, 2026  |  
|   |   | [docs(readme): refresh v1.5.4 screenshots and feature overview](https://github.com/yuhuan-dev/antigravity-usage-monitor/commit/942a09ab8e18f71411635abef7fb2a82d5cc25b1 "docs\(readme\): refresh v1.5.4 screenshots and feature overview")  | Nov 23, 2026  |  
|   |   | [fix(host-i18n): restore expanded step translation, join adjacent text…](https://github.com/yuhuan-dev/antigravity-usage-monitor/commit/dfada8bbd97dd2b56a41c88e92be4941a6741952 "fix\(host-i18n\): restore expanded step translation, join adjacent text runs, and sync 2.36.0 packs

- Replace broad .bleed-contain skip class with exact agent-message-bubble
  data-testid exemption so expanded Worked-for step lists translate while AI
  reply bubbles remain untouched.
- Translate contiguous sibling Text node runs as a single lossless group so
  React multi-node interpolations like "No " + "automations" + " yet" render
  naturally without split-word mistranslation and restore cleanly.
- Sync all 6 host-i18n packs \(zh-CN@1.0.5, zh-TW/ja-JP/ko-KR/de-DE/fr-FR@1.0.2\)
  for Antigravity 2.36.0 plus CloudCode quota copy, Reveal in Finder, and
  Project/Workspace context menus.

Closes #68")  | Nov 28, 2026  |  
| [sidecars/panel](https://github.com/yuhuan-dev/antigravity-usage-monitor/tree/main/sidecars/panel "This path skips through empty directories")  | [sidecars/panel](https://github.com/yuhuan-dev/antigravity-usage-monitor/tree/main/sidecars/panel "This path skips through empty directories")  | [test(panel): consume post-drag click suppressor in capsule slot test](https://github.com/yuhuan-dev/antigravity-usage-monitor/commit/43e44aa64f6f7fe30c959ef5ca5646db448645b8 "test\(panel\): consume post-drag click suppressor in capsule slot test")  | Nov 29, 2026  |  
|   |   | [fix(ci): resolve cross-platform line ending, locale, path, and Linux …](https://github.com/yuhuan-dev/antigravity-usage-monitor/commit/fde6d9c473eb2c79d16de5e22dd183c78322ffac "fix\(ci\): resolve cross-platform line ending, locale, path, and Linux smoke test failures

- Add .gitattributes enforcing LF line endings so Windows checkouts preserve LF bundles and host-i18n SHA-256 integrity.

- Use path.win32 in collectNativeOAuthBinaryCandidates, handle POSIX temp paths when mocking win32 in revealLocalSessionPath, and build valid 3-slash file:// URIs on POSIX.

- Pin zh-CN locale explicitly in Chinese-string assertions and use a standalone non-multi-call binary in Linux symlink collect_pids smoke tests \(plus readlink -f canonicalization\).")  | Nov 26, 2026  |  
|   |   | [feat(panel): add Antigravity host UI localization and language packs](https://github.com/yuhuan-dev/antigravity-usage-monitor/commit/8a01705e6fa6d83c0dc729772af0e741b7891ec5 "feat\(panel\): add Antigravity host UI localization and language packs

- Add standalone host-i18n language pack manager with GitHub/jsDelivr
  download, SHA-256 integrity checks, offline light/deep tier switching,
  and lossless DOM translation over the CDP window bridge
- Add Settings -> General host interface language controls, untranslated
  UI string collector, and loopback-only /api/host-i18n endpoints
- Include zh-CN layered language pack assets and source/audit/build scripts
  under host-i18n/ while keeping the Release ZIP runtime whitelist isolated")  | Nov 25, 2026  |  
|   |   | [chore(release): bump version to v1.5.8](https://github.com/yuhuan-dev/antigravity-usage-monitor/commit/aad601df9c359effc3e812a2ff519c99b71c8b07 "chore\(release\): bump version to v1.5.8

- Bump plugin.json, sidecars/panel/package.json, and pricing-catalog.json latestPluginVersion to 1.5.8 \(catalogVersion 2026.11.30.1\).

- Refresh sidecars/panel/index.html asset cache-buster and add the 1.5.8 section to CHANGELOG.md.")  | Nov 29, 2026  |  
|   |   |   | Nov 12, 2026  |  
|   |   | [feat(vscode): support VS Code official Antigravity extension and Remo…](https://github.com/yuhuan-dev/antigravity-usage-monitor/commit/2503ca9b28f4fd222da04a0a73fde0b55ab9b0f9 "feat\(vscode\): support VS Code official Antigravity extension and Remote-SSH gating

Merge official VS Code / VS Code Insiders Antigravity extension support into release/v1.5.7 while preserving all v1.5.7 Bento metrics, topbarMultiSessionMode, memory tuning, and quota plan-tier hardening changes:

- Add backend/vscode-host-support.mjs and extend devtools-port-probe, window-bridge, ide-remote-ssh, endpoint-registry, and ls-rpc for VS Code product isolation, argv.json debug-port management, Remote-SSH native WebSocket RPC + remote agy CLI fallback, and multi-window coexistence.
- Add independent vsCodeMountMode setting across schema, normalization, settingsBackup \(46 portable keys\), SettingsStructureTab, WindowOverlayShell, overlayHostAnchors, and all 7 UI locales.
- Rebuild sidecars/panel/app.js and index.html, and add full regression coverage in vscode-extension-support.test.mjs.")  | Nov 28, 2026  |  
|   |   | [feat(vscode): support VS Code official Antigravity extension and Remo…](https://github.com/yuhuan-dev/antigravity-usage-monitor/commit/2503ca9b28f4fd222da04a0a73fde0b55ab9b0f9 "feat\(vscode\): support VS Code official Antigravity extension and Remote-SSH gating

Merge official VS Code / VS Code Insiders Antigravity extension support into release/v1.5.7 while preserving all v1.5.7 Bento metrics, topbarMultiSessionMode, memory tuning, and quota plan-tier hardening changes:

- Add backend/vscode-host-support.mjs and extend devtools-port-probe, window-bridge, ide-remote-ssh, endpoint-registry, and ls-rpc for VS Code product isolation, argv.json debug-port management, Remote-SSH native WebSocket RPC + remote agy CLI fallback, and multi-window coexistence.
- Add independent vsCodeMountMode setting across schema, normalization, settingsBackup \(46 portable keys\), SettingsStructureTab, WindowOverlayShell, overlayHostAnchors, and all 7 UI locales.
- Rebuild sidecars/panel/app.js and index.html, and add full regression coverage in vscode-extension-support.test.mjs.")  | Nov 28, 2026  |  
|   |   | [feat(panel): restore IDE mount compatibility, add composer dock mode,…](https://github.com/yuhuan-dev/antigravity-usage-monitor/commit/ad33e9cc62a16aa4bcee8ac0c892c4b9282bc5d6 "feat\(panel\): restore IDE mount compatibility, add composer dock mode, and refine chart tooltips")  | Nov 14, 2026  |  
|   |   | [chore(release): bump version to v1.5.8](https://github.com/yuhuan-dev/antigravity-usage-monitor/commit/aad601df9c359effc3e812a2ff519c99b71c8b07 "chore\(release\): bump version to v1.5.8

- Bump plugin.json, sidecars/panel/package.json, and pricing-catalog.json latestPluginVersion to 1.5.8 \(catalogVersion 2026.11.30.1\).

- Refresh sidecars/panel/index.html asset cache-buster and add the 1.5.8 section to CHANGELOG.md.")  | Nov 29, 2026  |  
|   |   | [chore(release): bump version to v1.5.8](https://github.com/yuhuan-dev/antigravity-usage-monitor/commit/aad601df9c359effc3e812a2ff519c99b71c8b07 "chore\(release\): bump version to v1.5.8

- Bump plugin.json, sidecars/panel/package.json, and pricing-catalog.json latestPluginVersion to 1.5.8 \(catalogVersion 2026.11.30.1\).

- Refresh sidecars/panel/index.html asset cache-buster and add the 1.5.8 section to CHANGELOG.md.")  | Nov 29, 2026  |  
| View all files |  
## Repository files navigation
# Antigravity Usage & Speed Monitor
Local usage, speed, context, and quota monitor for Google Antigravity 2.0, Antigravity IDE, VS Code (official extension), and Antigravity CLI, with no external npm dependencies.
English · [简体中文](https://github.com/yuhuan-dev/antigravity-usage-monitor/blob/main/README.zh-CN.md)
[Features](https://github.com/yuhuan-dev/antigravity-usage-monitor#features) · [Screenshots](https://github.com/yuhuan-dev/antigravity-usage-monitor#screenshots) · [Client Support](https://github.com/yuhuan-dev/antigravity-usage-monitor#client-support) · [Installation](https://github.com/yuhuan-dev/antigravity-usage-monitor#installation) · [Usage](https://github.com/yuhuan-dev/antigravity-usage-monitor#usage) · [Development](https://github.com/yuhuan-dev/antigravity-usage-monitor#local-development)
[Latest Release](https://github.com/yuhuan-dev/antigravity-usage-monitor/releases/latest) · [Download ZIP (`usage-monitor.zip`)](https://github.com/yuhuan-dev/antigravity-usage-monitor/releases/latest/download/usage-monitor.zip)
## Features
  * **Live Metrics & Customizable Layout**: Tracks output speed (`tok/s`), time-to-first-token (`TTFT`), session average speed, step/session USD cost, cache hit rate, tightest remaining quota, and session tokens. You can choose and reorder the overview metric cards (4 shown by default out of 9 options) and section blocks.
  * **10-Category Context Breakdown** : Shows the token breakdown of the latest request across assistant replies, tool results, user messages, subagent notifications, checkpoints, system prompts, system tools, MCP tools, skills, and user rules, with a switcher between the main agent and spawned subagents.
  * **Quota Pool Tracking, Lease Reservation & Burn-Rate Reference**: Reads 5-hour and weekly quotas, reset timers, and cycle consumption across `Gemini`, `Gemini 4 Argon`, `Gemini 4 Carbon`, and `Claude & GPT` pools (plus Ultra `5x / 20x` tier badges), renders an in-flight lease reservation segment with an account-isolated per-model burn-rate & equivalent full-pool cost popover (`?`), and preserves cached quota data with a stale notice when upstream is temporarily unavailable.
  * **Account Sign-in and Switching on Windows** : Choose Sign in with Google under Preferences → Account. Browser authorization automatically adds the account and loads its quota. Existing refresh tokens and OAuth JSON can also be imported. Switch and restart closes and reopens the App and newer IDE sharing its sign-in. Save your work before switching.
  * **Main Agent, Subagents, Swarm & SSH Isolation**: Merges main agent, subagent, and Native Swarm worker steps in chronological order (or filters by individual agent), renders optional turn rails, expands running tasks inline, and isolates per-window caches and quotas across multiple SSH Remote windows (`endpointId`).
  * **Call Details, Timing Tooltips & Anomaly Chips**: Includes **By Step** and **By Model** tabs (with multi-model LOESS throughput/TTFT fit charts), clickable column sorting, hover TTFT/duration stage breakdowns, accent-highlighted compaction rows with diagnostic tooltips, and an optional live search & 9-category anomaly/compaction/low-cache/slow-TTFT filter toolbar. Supports 2–14 configurable columns and custom token DSL strings such as `context:in:cache`.
  * **Historical Usage, Project Attribution & Heatmap**: Summarizes tokens, uncached input vs. cache-read savings, thinking/output split, smooth hourly/daily trend curves (switching automatically to a GitHub-style daily calendar heatmap over `>90` days), **Model / Project (Workspace) / Session** rankings, client attribution (`Desktop App` / `IDE` / `CLI`), and monthly bar charts with pointer-following breakdown popovers across `Today`, `1d`, `7d`, `14d`, `30d`, `All`, or custom date/time ranges.
  * **Native`.xlsx` / Markdown Exports & Settings Backup**: Exports multi-sheet localized Excel (`.xlsx`) workbooks and Markdown summaries for both Usage Statistics and Call Details directly to `~/Downloads` with an in-app reveal toast, plus portable JSON preference backup/import.
  * **Cross-Client Session Migration** : Built-in opt-in session migrator (`Preferences → Other`) moves or clones conversations across `Antigravity CLI` ↔ `Desktop App / IDE` and `Legacy IDE (.db)` with isolated UUID rewriting to prevent cross-client mirror collisions or double billing.
  * **Multi-Client Capsules & CLI `statusLine` Modes**: Integrates as a titlebar or composer capsule (with ring quota gauges and main-agent context lock) and auxiliary sidebar in Antigravity 2.0, a titlebar/composer capsule in Antigravity IDE, a single-line 24-bit ANSI `statusLine` in Antigravity CLI (`--style pill|bar|compact`, `--preset compact|balanced|full`, `--json`), and a standalone local web UI.
  * **VS Code Extension & Remote-SSH Support**: Auto-provisions `~/.vscode/argv.json` (respecting `autoConfigureLaunch`) and mounts inside the chat input box by default via an independent `vsCodeMountMode` setting (switchable to Top Bar, without Sidebar Only); supports local and Remote-SSH endpoint isolation, instant conversation following, and remote `agy` CLI plugin fallback on the Top Bar while skipping hosts without Antigravity plugins.
  * **No`app.asar` Modification & Desktop 2.33.0+ Auto-Provisioning**: Titlebar/composer injection and context hooks run in memory over local CDP (`DevToolsActivePort`). Automatically provisions Desktop `2.33.0+` user shortcuts/launchers (with one-click out-of-job host relaunch) and `~/.antigravity-ide/argv.json` without touching installation binaries or `app.asar`.
  * **Per-Model Context Windows (Main & Subagent/Swarm)**: Sets context window limits per model series or follows host defaults, with independent toggles for the main agent (CDP request hook), spawned subagents / Swarm workers (local loopback CloudCode proxy), and CLI (`AGY_CLI_AUTO_COMPACT_OVERRIDE`).
  * **Appearance, Offline Storage & Cloud Updates**: Supports `zh-CN` / `en-US` / host language, borderless Modern UI, `sm / md / lg / xl` font scaling, 6 theme accents plus host matching, offline reading from CLI SQLite + WAL, `annotations/*.pbtxt`, `transcript.jsonl`, and `.deep_stats_cache.json`, GitHub [`pricing-catalog.json`](https://github.com/yuhuan-dev/antigravity-usage-monitor/blob/main/pricing-catalog.json) sync, and in-panel release updates (`manual` / `auto` / `off`).


## Screenshots
### IDE & CLI  
|  **Antigravity IDE** Titlebar capsule and hover popover showing step cost, context usage, and pool quotas  |  
| --- |  
|  **Antigravity CLI (`agy`)** Single-line 24-bit ANSI bottom `statusLine` with active count, TPS, TTFT, step cost, and color-coded quota/context pill gauges  |  
### Panel Tabs  
|  **Live Overview** TPS, TTFT, 10-category context bar, quota pools with lease reservation, and live Swarm/subagent tasks  |  **Usage Statistics** Token totals, cache hit rate, smooth trend chart, and Model / Project / Session rankings  |  **Call Details** Sortable main, Swarm, and subagent step rows with turn rail, compaction highlight, tokens, and cost  |  
| --- | --- | --- |  
## Client Support  
| Client  | Status Capsule / Bar  | Panel UI  | Offline SQLite & Logs  | Per-Model Context Limit  | Modifies `app.asar`  |  
| --- | --- | --- | --- | --- | --- |  
| **Antigravity 2.0 (Desktop)**  | Titlebar / Composer  | Popover + Right Sidebar  | Yes  | CDP Hook + Local CloudCode Proxy  | No  |  
| **Antigravity IDE**  | Titlebar / Composer  | Capsule Popover  | Yes  | CDP Hook + Local CloudCode Proxy  | No  |  
| **VS Code (Extension / Remote-SSH)**  | Input Box (Default) / Top Bar  | Capsule Popover  | Yes  | Per-Host / Endpoint  | No  |  
| **Antigravity CLI (`agy`)**  | Native ANSI `statusLine`  | Standalone Web (`--port`)  | Yes (`node:sqlite` + `.pbtxt`)  | `AGY_CLI_AUTO_COMPACT_OVERRIDE`  | No  |  
| **SSH Remote / Headless Linux**  | Per-Endpoint Capsule / ANSI `statusLine`  | SSH Overlay / `--token` Web  | Yes  | Per-Endpoint Hook / Env  | No  |  
Note
On **Antigravity Desktop 2.33.0+** and **Antigravity IDE** , enabling the plugin automatically provisions user launch shortcuts / `~/.antigravity-ide/argv.json` with `"remote-debugging-port": "0"` via a zero-tool MCP keep-alive entry (`0` context tokens). On Desktop `2.33.0+` you can click **One-Click Relaunch** directly inside the panel banner; on IDE, restart once after first activation so the titlebar capsule can attach.
## Installation
Keep the folder name as `usage-monitor`. **No`npm install` is needed.**
### Option 1: Release ZIP
Download [`usage-monitor.zip`](https://github.com/yuhuan-dev/antigravity-usage-monitor/releases/latest/download/usage-monitor.zip) and extract it into `~/.gemini/config/plugins/` so the directory path is `~/.gemini/config/plugins/usage-monitor`.
Windows PowerShell command for ZIP installation

```
$pluginsDir = "$env:USERPROFILE\.gemini\config\plugins"
New-Item -ItemType Directory -Path $pluginsDir -Force | Out-Null
Invoke-WebRequest -Uri "https://github.com/yuhuan-dev/antigravity-usage-monitor/releases/latest/download/usage-monitor.zip" -OutFile "$env:TEMP\usage-monitor.zip"
Expand-Archive -Path "$env:TEMP\usage-monitor.zip" -DestinationPath $pluginsDir -Force
```

### Option 2: Git Clone

```
# Windows (PowerShell)
git clone --filter=blob:none --single-branch https://github.com/yuhuan-dev/antigravity-usage-monitor.git "$env:USERPROFILE\.gemini\config\plugins\usage-monitor"
```


```
# macOS / Linux
git clone --filter=blob:none --single-branch https://github.com/yuhuan-dev/antigravity-usage-monitor.git ~/.gemini/config/plugins/usage-monitor
```

Or ask Antigravity directly:

```
Clone https://github.com/yuhuan-dev/antigravity-usage-monitor with --filter=blob:none --single-branch to ~/.gemini/config/plugins/usage-monitor and enable the plugin

```

## Usage
  1. Open **Customizations → Installed** in the left sidebar and enable `usage-monitor`.
  2. **Antigravity 2.0 (Desktop)** : 
     * Mounts a capsule in the top-right titlebar (**hover** for summary, **click** for the 4-tab popover, **right-click** to refresh), alongside the right auxiliary sidebar pane.
  3. **Antigravity IDE** : 
     * **Restart Antigravity IDE once** after enabling for the first time. Keep **Mount Mode** on **Dual-mount** and click the top-bar capsule to open the panel.
  4. **VS Code (Extension / Remote-SSH)** : 
     * **Restart VS Code once** after first activation (`~/.vscode/argv.json` is auto-configured when `autoConfigureLaunch` is enabled). Mounts inside the chat **Input Box** by default (switchable to **Top Bar** , independent of Desktop's mount setting). Remote-SSH windows isolate endpoints per host and follow conversations automatically; hosts with only the `agy` CLI `usage-monitor` plugin mount on the Top Bar automatically, while hosts with neither plugin are skipped.
  5. **Antigravity CLI (`agy`)**: 
     * When `~/.gemini/antigravity-cli` exists, `statusLine` in `settings.json` is configured automatically (existing third-party `statusLine.command` entries are left untouched) to render a single-line ANSI bar (`● 1 active   38.1 t/s | 0.85s | ◎ 17%`).
     * Toggle via `/statusline` in `agy` or **Preferences → Structure → Mount & Capsule Bar**.
  6. **Standalone Web Server (Headless / Remote)** :



```
# 1. Start on the host (listens on 127.0.0.1:8787 by default)
node ~/.gemini/config/plugins/usage-monitor/sidecars/panel/standalone.mjs --port 8787

# 2. Forward the port locally and open http://localhost:8787
ssh -L 8787:127.0.0.1:8787 user@your-server
```

Standalone CLI flags, background auto-start, and non-loopback token auth
  * **Auto-start with`agy`** : Set `USAGE_MONITOR_STANDALONE_PORT=8787` or `"standalonePort": 8787` in `~/.gemini/antigravity-cli/sidecar_data/usage-monitor/panel/data/settings.json` to start the web UI together with the MCP sidecar supervisor.
  * **Non-loopback auth** : Binding to `0.0.0.0` or a LAN address requires `--token <secret>` (or `USAGE_MONITOR_STANDALONE_TOKEN`); starting on a non-loopback address without a token is rejected.
  * **Overrides** : Supports `--data-dir`, `--app-data-dir`, `--gemini-dir`, `--ls-addr`, and `--csrf-token`.
  * **Offline fallback** : When `agy` is not running, the backend reads `~/.gemini/antigravity-cli` (`conversation_summaries.db`, `conversations/*.db`, `annotations/*.pbtxt`, and `transcript.jsonl`) and switches to live RPC once `agy` starts.


## Configuration & Calculation Notes
UI options: mount mode, capsule slots, token formats, model IDs, and context limits
  * **Mount Mode & Width**: Switch between **Dual-mount (Top Bar + Sidebar)** , **Composer** , and **Sidebar only**. Popover width defaults to **Auto Fit** (expands within window bounds for wide tables) or a fixed width (`440–1080 px`).
  * **Capsule Slots** : Choose 1–5 metric slots and reorder them (default: Output Speed, TTFT, Context Usage), plus an optional toggle for the active-session indicator.
  * **Call Details Table & Token Format**: Toggle agent badges, turn rail (off by default), and speed color grading (off by default). Choose `Ctx / Think / Reply`, `In / Out / Cache` (with per-item USD tooltips), or custom format strings like `context:new:cache` or `in:out:cache`.
  * **Model Name Format** : Choose **Compact short alias** (`argon-4-high`), **Full raw ID** , or **Trimmed raw ID** (strips `gemini-` / `claude-` / `gpt-` prefixes while keeping `·compact` suffixes intact).
  * **Per-Model Context Limits** : Configure limits per model across thinking levels or follow host defaults under **Preferences → Other → Model Context Settings**. App/IDE applies saved rules at startup; CLI sets `AGY_CLI_AUTO_COMPACT_OVERRIDE`.

Model identification, compaction inference, and cost estimation rules
  * **Model Resolution** : Read from each step's raw usage payload or matching generator metadata; explicit models are never overwritten. When an automatic compaction step omits the model field, it is inferred from adjacent steps in the same conversation (checking prior steps first, then following steps, preferring the same provider) for display and estimation, or shown as unknown compaction if none exist.
  * **Cost Calculation** : If a model or price entry cannot be resolved, step cost is shown as pending while tokens still count toward totals; session totals sum all resolved steps. USD numbers are estimated from public per-million-token API pricing in [`pricing-catalog.json`](https://github.com/yuhuan-dev/antigravity-usage-monitor/blob/main/pricing-catalog.json) for reference only and do **not** reflect subscription quota consumption.
  * **Cache & Speed Averages**: Upgrading re-checks cached entries against raw trajectory data while preserving token counts and valid timings. Compaction steps display request TPS in step tables but are excluded from session speed and TTFT averages.

Updating and data directory
  * **In-Panel Update** : When a new GitHub release is available, a version badge appears next to the capsule and in the panel header. Update mode (`Manual` / `Auto` / `Off`) and price catalog sync can be configured under **Preferences → Other**.
  * **Manual Git Update** : 
    * Windows: `git -C "$env:USERPROFILE\.gemini\config\plugins\usage-monitor" pull --ff-only`
    * macOS / Linux: `git -C ~/.gemini/config/plugins/usage-monitor pull --ff-only`
    * Toggle the plugin off and back on in **Customizations → Installed**.
  * **Data Persistence** : Settings and parsed caches live in `~/.gemini/antigravity/sidecar_data/usage-monitor/` (or `sidecars/panel/.data/` in standalone mode), so updates keep existing history intact.


## Local Development
All backend and frontend modules use pure Node.js ESM and a lightweight custom reactive component & incremental DOM patch engine (`defineComponent` + `domPatch`, with Shadow DOM isolation for host overlays) and **no external npm dependencies** (Node.js 22.5+ is recommended for built-in `node:sqlite`).

```
cd sidecars/panel

# Rebuild app.js and styles.css after modifying src/
npm run build

# Run unit and integration tests
npm test
```

## Contributing & License
Issues and pull requests are welcome. If you modify files under `sidecars/panel/src/`, please rebuild via `npm run build` and make sure `npm test` passes.
Licensed under the [GNU General Public License v3.0](https://github.com/yuhuan-dev/antigravity-usage-monitor/blob/main/LICENSE).
## Star History
## About
Real-time Google Antigravity monitor for token usage, context windows, quotas, generation speed (TPS), TTFT and subagent analytics.
### Topics
[antigravity](https://github.com/topics/antigravity)[antigravity-cli](https://github.com/topics/antigravity-cli)[antigravity-extension](https://github.com/topics/antigravity-extension)[antigravity-i18n](https://github.com/topics/antigravity-i18n)[antigravity-ide](https://github.com/topics/antigravity-ide)[antigravity-plugin](https://github.com/topics/antigravity-plugin)[antigravity-plugins](https://github.com/topics/antigravity-plugins)[context-window](https://github.com/topics/context-window)[context-windows](https://github.com/topics/context-windows)[gemini](https://github.com/topics/gemini)[google-antigravity](https://github.com/topics/google-antigravity)[llm-monitoring](https://github.com/topics/llm-monitoring)[quota-monitor](https://github.com/topics/quota-monitor)[quota-monitoring](https://github.com/topics/quota-monitoring)[token-usage](https://github.com/topics/token-usage)[token-usage-analytics](https://github.com/topics/token-usage-analytics)[token-usage-monitor](https://github.com/topics/token-usage-monitor)
### Resources
### Stars
**910** stars
### Watchers
**0** watching
### Forks
[ forks](https://github.com/yuhuan-dev/antigravity-usage-monitor/forks)
## 
[ v1.5.8 - 安全审查常驻监测及步序标记、俄语界面支持、结构纯画布直控及配额修复Latest Nov 29, 2026 ](https://github.com/yuhuan-dev/antigravity-usage-monitor/releases/tag/v1.5.8)
## 
## Languages
  * [JavaScript94.5%](https://github.com/yuhuan-dev/antigravity-usage-monitor/search?l=javascript)
  * [CSS5.1%](https://github.com/yuhuan-dev/antigravity-usage-monitor/search?l=css)
  * [Other0.4%](https://github.com/yuhuan-dev/antigravity-usage-monitor/search?l=Other)


You can’t perform that action at this time. 
