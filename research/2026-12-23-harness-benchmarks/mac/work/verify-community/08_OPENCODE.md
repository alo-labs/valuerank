# OpenCode — harness benchmark report

**Status: PASS** (7/7 scenarios verified) · **OpenCode 2.6.6** · **Ubuntu 26.04.1 LTS** · **x86_64** · **[run #4](https://github.com/ribauderie/HarnessAnalysis/actions/runs/50794327070)**

Generated automatically by [`scripts/render_opencode_report.py`](scripts/render_opencode_report.py) from [`results/opencode/latest.json`](results/opencode/latest.json). Run timestamp: `2026-12-21T11:51:22Z` · origin: `github-actions` · event: `schedule`.

This benchmark measures the **harness itself** — installation cost, process startup, request anatomy, tool-call round trips, streaming throughput, session continuation, server startup, CLI latency, memory, and disk footprint — against a deterministic local OpenAI-compatible mock provider. Model quality is out of scope.

## At a glance

| Metric | Value | Notes |
|---|---|---|
| Installer end-to-end | 1.98 s | download 97.5 ms + install 1,882.4 ms |
| Installed binary | 259.05 MB | sha256 `5328c4344c27` |
| Cold `opencode run` | 1,447 ms | fresh profile · 2 LLM requests · exit 0 |
| Warm `opencode run` | 2,023 ms | same profile, new session |
| Tool loop | 2,098 ms | 2 tool calls (22.0 ms in tools) · 3 main LLM turns |
| Streaming 512 tokens | 10,240.0 tok/s | event span 50.0 ms · 40,940.0 chars/s |
| Injected 250 ms model delay | 2,532 ms wall | delta vs warm simple: 508.3 ms |
| `opencode serve` startup | 335.5 ms | to HTTP 200 `/api/info` · 146.7 MB RSS |
| Peak child RSS | 623.0 MB | max of wait4 `ru_maxrss` and sampled process tree |
| Profile footprint | 1.34 MiB | data 1.34 MiB · DB 1.29 MiB · logs 56.5 KiB |

## Environment

| Field | Value |
|---|---|
| GitHub Actions | yes |
| Workflow run | [run #4](https://github.com/ribauderie/HarnessAnalysis/actions/runs/50794327070) — OpenCode benchmark |
| Event / ref | schedule / main |
| Commit | `d33f8e4d1b01` |
| Repository | [ribauderie/HarnessAnalysis](https://github.com/ribauderie/HarnessAnalysis) |
| Runner | GitHub Actions 1000000296 · ubuntu26 20261214.36.1 |
| Runner OS / arch | Linux / X64 |
| Operating system | Ubuntu 26.04.1 LTS (7.0.0-1024-azure) |
| Architecture | x86_64 |
| CPU | AMD EPYC 7763 64-Core Processor · 4 logical CPUs |
| Memory | 15.61 GiB |
| Disk (sandbox filesystem) | 85.58 GiB free of 144.35 GiB |
| Python | 3.14.4 |
| OpenCode version | 2.6.6 |
| Binary | `/home/runner/work/_temp/opencode-install-home/.opencode/bin/opencode` · 259.05 MB · sha256 `5328c4344c27` |
| Headless invocation | `opencode run --standalone --format json --auto` |
| Isolated profile | yes — temp HOME and XDG dirs, global config/plugins/auth excluded |

## Install measurement

| Install metric | Value |
|---|---|
| Installer URL | `https://opencode.ai/install` |
| Script download | HTTP 200 · 18.5 KiB · 81.4 ms (curl total; connect 42.8 ms, TTFB 80.2 ms) |
| Download wall time | 97.5 ms |
| Installer execution | 1,882 ms |
| Total install | 1,980 ms (1.98 s) |
| Version reported | `2.6.6` (`opencode v2.6.6`) |
| Binary path | `/home/runner/work/_temp/opencode-install-home/.opencode/bin/opencode` → `/home/runner/work/_temp/opencode-install-home/.opencode/bin/opencode` |
| Binary size | 271,636,656 bytes (259.053 MB) |
| SHA-256 | `5328c4344c275168580a3c44657079ecfa4edd5d63602cf98acd3aec76463134` |
| Installer log | 1,065 bytes (tail below) |

<details><summary>Installer log tail</summary>

```text
Installing opencode version: 2.6.6
Added /home/runner/work/_temp/opencode-install-home/.opencode/bin to $GITHUB_PATH
▄
█▀▀█ █▀▀█ █▀▀█ █▀▀▄ █▀▀▀ █▀▀█ █▀▀█ █▀▀█
█░░█ █░░█ █▀▀▀ █░░█ █░░░ █░░█ █░░█ █▀▀▀
▀▀▀▀ █▀▀▀ ▀▀▀▀ ▀  ▀ ▀▀▀▀ ▀▀▀▀ ▀▀▀▀ ▀▀▀▀
OpenCode includes free models, to start:
cd <project>  # Open directory
opencode      # Run command
For more information visit https://opencode.ai/docs
```

</details>

## Headless `opencode run` scenarios

| Scenario | Exit | Verified | Wall (ms) | First req / first main (ms) | LLM reqs (all/title/main) | Tokens in / out | Tools | Peak RSS (MB) | Event span (ms) |
|---|---|---|---|---|---|---|---|---|---|
| `cold_simple` | 0 | yes | 1,447 | 1,287 / 1,317 | 2 / 1 / 1 | 6,506 / 1 | 0 | 434.0 | 12.0 |
| `warm_simple` | 0 | yes | 2,023 | 1,184 / 1,877 | 2 / 1 / 1 | 6,506 / 1 | 0 | 604.9 | 9.0 |
| `tool_loop` | 0 | yes | 2,098 | 1,186 / 1,219 | 4 / 1 / 3 | 19,799 / 17 | 2 | 610.6 | 98.0 |
| `stream_512` | 0 | yes | 2,246 | 1,260 / 1,300 | 2 / 1 / 1 | 6,511 / 512 | 0 | 623.0 | 50.0 |
| `delay_250` | 0 | yes | 2,532 | 2,115 / 2,139 | 2 / 1 / 1 | 6,507 / 1 | 0 | 594.7 | 13.0 |
| `continue_1` | 0 | yes | 1,518 | 1,367 / 1,388 | 2 / 1 / 1 | 6,512 / 1 | 0 | 407.1 | 9.0 |
| `continue_2` | 0 | yes | 1,544 | 1,410 / 1,410 | 1 / 0 / 1 | 6,546 / 2 | 0 | 397.2 | 13.0 |

Verification details:

- `cold_simple` — reply='PONG'
- `warm_simple` — reply='PONG'
- `tool_loop` — reply='TOOL_OK', file=ok, tools=['write', 'read']
- `stream_512` — tokens=512, chars=2047, match=True
- `delay_250` — reply='PONG'
- `continue_1` — reply='ALPHA'
- `continue_2` — reply='ALPHA BETA', history_ok=True
- Session continuation: same session ID; mock context carried `ALPHA`=True

`Wall` is parent wall-clock from spawn to `wait4` reap, including the private standalone server startup, title-generation call, main call, and streamed output. `Tokens in/out` are sums reported by OpenCode from mock usage chunks; prompt tokens are an estimate (`request body bytes / 4`), not tokenizer-exact. `Event span` is the spread of OpenCode JSON event timestamps.

### Request anatomy

Every fresh headless session produces a title-generation request and one or more main agent requests. Tool turns replay the full transcript each call.

**`cold_simple`** — 2 recorded request(s)

| Req | Kind | Offset (ms) | Duration (ms) | TTFB (ms) | Body (B) | Msgs (roles) | Tool results | Tools offered | Stream | SSE events | Out tok | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | title | 1,287 | 0.4 | 0.2 | 2,145 | 2 (su) | 0 | 0 | yes | 3 | 2 | [bench:simple] |
| 2 | main | 1,317 | 0.6 | 0.4 | 26,025 | 2 (su) | 0 | 12 | yes | 4 | 1 | [bench:simple] |

**`tool_loop`** — 4 recorded request(s)

| Req | Kind | Offset (ms) | Duration (ms) | TTFB (ms) | Body (B) | Msgs (roles) | Tool results | Tools offered | Stream | SSE events | Out tok | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | title | 1,186 | 0.3 | 0.2 | 2,218 | 2 (su) | 0 | 0 | yes | 3 | 2 | [bench:tool] |
| 2 | main | 1,219 | 0.6 | 0.3 | 26,098 | 2 (su) | 0 | 12 | yes | 4 | 8 | [bench:tool] · tool→write |
| 3 | main | 1,270 | 0.6 | 0.4 | 26,408 | 4 (suat) | 1 | 12 | yes | 4 | 8 | [bench:tool] · tool→read |
| 4 | main | 1,313 | 0.6 | 0.4 | 26,694 | 6 (suatat) | 2 | 12 | yes | 3 | 1 | [bench:tool] |

**`continue_2`** — 1 recorded request(s)

| Req | Kind | Offset (ms) | Duration (ms) | TTFB (ms) | Body (B) | Msgs (roles) | Tool results | Tools offered | Stream | SSE events | Out tok | Notes |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | main | 1,410 | 0.6 | 0.4 | 26,186 | 4 (suau) | 0 | 12 | yes | 3 | 2 | [bench:continue:2] · history has ALPHA |

## Tool execution

| Scenario | Tool | Status | Duration (ms) | Input | Output preview |
|---|---|---|---|---|---|
| `tool_loop` | `write` | completed | 11.0 | `{"path": "mock_output.txt", "content": "hello from mock\n"}` | Created file successfully: mock_output.txt |
| `tool_loop` | `read` | completed | 11.0 | `{"path": "mock_output.txt"}` | Read file mock_output.txt, lines 1-1 1: hello from mock |

File assertion: `mock_output.txt` exists=True, bytes=16, content_ok=True; tool sequence ok=True.

## Token accounting

| Scenario | Input tok | Output tok | Reasoning tok | Cache read / write | Cost | Mock prompt tok | Mock completion tok | Request body (B) | Response body (B) |
|---|---|---|---|---|---|---|---|---|---|
| `cold_simple` | 6,506 | 1 | 0 | 0 / 0 | 0.0000 | 7,042 | 3 | 28,170 | 1,473 |
| `warm_simple` | 6,506 | 1 | 0 | 0 / 0 | 0.0000 | 7,042 | 3 | 28,170 | 1,473 |
| `tool_loop` | 19,799 | 17 | 0 | 0 / 0 | 0.0000 | 20,353 | 19 | 81,418 | 3,355 |
| `stream_512` | 6,511 | 512 | 0 | 0 / 0 | 0.0000 | 7,052 | 514 | 28,210 | 105,519 |
| `delay_250` | 6,507 | 1 | 0 | 0 / 0 | 0.0000 | 7,044 | 3 | 28,176 | 1,273 |
| `continue_1` | 6,512 | 1 | 0 | 0 / 0 | 0.0000 | 7,054 | 3 | 28,222 | 1,274 |
| `continue_2` | 6,546 | 2 | 0 | 0 / 0 | 0.0000 | 6,546 | 2 | 26,186 | 639 |

`Input tok` / `Output tok` come from OpenCode's `step_finish` token accounting (mock-scripted usage). `Mock prompt tok` and `Mock completion tok` are the raw usage chunks sent by the provider. Mock prices are zero, so reported cost is 0.

## Streaming and latency

| Measurement | Stream (512 tokens) | Injected 250 ms delay |
|---|---|---|
| Wall (ms) | 2,246 | 2,532 |
| Event span (ms) | 50.0 | 13.0 |
| First request (ms) | 1,260 | 2,115 |
| Main request duration, mock side (ms) | 9.2 | 250.7 |
| Output tokens | 512 | 1 |
| Tokens/s (event clock) | 10,240.0 | — |
| Tokens/s (mock request clock) | 55,591.8 | — |
| Chars/s (event clock) | 40,940.0 | — |
| Mock response bytes | 105,519 | 1,273 |
| Injected sleep (ms) | — | 250 |

Latency sanity check: `delay_250` wall minus `warm_simple` wall = 508.3 ms for an injected 250 ms provider sleep; the remainder is run-to-run noise.

## CLI command latency

| Command | Exit | Wall (ms) | Peak RSS (MB) | stdout (B) | Verified | stdout preview |
|---|---|---|---|---|---|---|
| `opencode --version` | 0 | 125.6 | 89.1 | 16 | yes | opencode v2.6.6 |
| `opencode --help` | 0 | 134.6 | 89.0 | 2,367 | n/a | DESCRIPTION OpenCode command line interface USAGE opencode <subcommand> [flags] [<directory>] ARGUMENTS directory string Directory to start OpenCode in (optional) FLAGS --standalone Run with a private server instead of the background service --server string Co |
| `opencode --standalone models` | 0 | 1,397 | 367.6 | 302 | yes | mock/mock-model opencode/big-pickle opencode/deepseek-v4.1-flash-free opencode/flint-v1.1-free opencode/hy4-flash-free opencode/iceman-free opencode/mimo-v2.6-flash-free opencode/muse-ember-1.1-free opencode/nemotron-3.5-lightning-free opencode/nemotron-3.5-su |
| `opencode debug paths` | 0 | 122.3 | 89.1 | 833 | n/a | home /tmp/opencode/harnessanalysis-opencode-6mfxmm2w/home data /tmp/opencode/harnessanalysis-opencode-6mfxmm2w/home/.local/share/opencode cache /tmp/opencode/harnessanalysis-opencode-6mfxmm2w/home/.cache/opencode config /tmp/opencode/harnessanalysis-opencode-6 |
| `opencode --standalone stats --json` | 0 | 558.3 | 240.9 | 1,189 | n/a | { "range": { "from": 1767225600000, "to": 1797853882641 }, "sessions": 6, "subagents": 0, "prompts": 7, "steps": 9, "tokens": { "input": 58887, "output": 535, "reasoning": 0, "cache": { "read": 0, "write": 0 } }, "cost": 0, "tools": { "mode": "detail", "totals |

## `opencode serve` API

| Serve metric | Value |
|---|---|
| Command | `/home/runner/work/_temp/opencode-install-home/.opencode/bin/opencode serve --hostname 127.0.0.1 --port 43057` |
| Ready | yes |
| Startup to HTTP 200 `/api/info` | 335.5 ms |
| HTTP status | 200 |
| RSS while serving | 146.7 MB (VmRSS 149,964 KiB, VmHWM 150,172 KiB, tree sampled 149,964 KiB) |
| Terminated cleanly (SIGTERM) | yes |
| Exit code after shutdown | 143 |
| API info keys | `version`, `pid`, `hostname`, `urls`, `paths`, `capabilities` |

`GET /api/info` response (truncated to 1,800 chars):

```json
{"version":"2.6.6","pid":2677,"hostname":"runnervmee2he","urls":["http://127.0.0.1:43057"],"paths":{"tmp":"/tmp/opencode/harnessanalysis-opencode-6mfxmm2w/tmp/opencode"},"capabilities":{"persistentPty":true}}
```

Process logs: stdout `server listening on http://127.0.0.1:43057 server password <redacted>` · stderr ``

## Disk footprint

| Component | Bytes | Human | Share of profile |
|---|---|---|---|
| Profile total | 1,409,504 | 1.34 MiB | 100.0% |
| Data dir | 1,409,504 | 1.34 MiB | 100.0% |
| Database files | 1,351,680 | 1.29 MiB | 95.9% |
| Logs | 57,824 | 56.5 KiB | 4.1% |
| Cache dir | 0 | 0 B | 0.0% |
| Config dir | 0 | 0 B | 0.0% |
| State dir | 0 | 0 B | 0.0% |
| Workspace | 543 | 543 B | — |

Sandbox profile file count: 2; workspace file count: 2. Paths are inside the temporary isolated HOME and are deleted after the run.

Largest files in the isolated profile:

| Relative path | Bytes | KiB |
|---|---|---|
| `.local/share/opencode/opencode.db` | 1,351,680 | 1,320.0 |
| `.local/share/opencode/log/opencode.log` | 57,824 | 56.5 |

## Run history

| Generated (UTC) | Run | OpenCode | Runner / arch | Cold (ms) | Warm (ms) | Tool loop (ms) | Stream (tok/s) | Serve startup (ms) | Peak RSS (MB) | Scenarios |
|---|---|---|---|---|---|---|---|---|---|---|
| 2026-12-19 15:42:55 UTC | local | `2.6.4` | local / aarch64 | 12,802 | 9,761 | 5,924 | 1,882.3 | 1,174 | 495.9 | 7/7 |
| 2026-12-19 15:44:20 UTC | [run #1](https://github.com/ribauderie/HarnessAnalysis/actions/runs/50506562669) | `2.6.4` | GitHub Actions 1000000293 / x86_64 | 2,096 | 1,286 | 1,359 | 12,800.0 | 318.2 | 601.6 | 7/7 |
| 2026-12-19 15:49:43 UTC | [run #3](https://github.com/ribauderie/HarnessAnalysis/actions/runs/50507100141) | `2.6.4` | GitHub Actions 1000000295 / x86_64 | 2,569 | 1,549 | 1,667 | 7,013.7 | 408.4 | 595.4 | 7/7 |
| 2026-12-21 11:51:22 UTC | [run #4](https://github.com/ribauderie/HarnessAnalysis/actions/runs/50794327070) ← this report | `2.6.6` | GitHub Actions 1000000296 / x86_64 | 1,447 | 2,023 | 2,098 | 10,240.0 | 335.5 | 623.0 | 7/7 |

History grows once per benchmark run via [`results/opencode/history.jsonl`](results/opencode/history.jsonl); the workflow commits the new entry and regenerated report.

## Methodology and limits

- **Mock provider, no model variance.** A deterministic localhost OpenAI-compatible server (`benchmarks/opencode/mock_provider.py`) scripts replies, tool calls, and SSE token chunks. The project config points a custom provider `mock/mock-model` at it through `@opencode/ai/providers/openai-compatible`; a dummy `MOCK_API_KEY` satisfies the provider env requirement.
- **Isolated profile.** Each run uses a fresh temporary `HOME`, `XDG_CONFIG_HOME`, `XDG_DATA_HOME`, `XDG_CACHE_HOME`, `XDG_STATE_HOME`, and `TMPDIR`, so global plugins, skills, MCP servers, and stored auth do not affect results or appear in the report.
- **Process accounting.** Every child is spawned in its own session and reaped with `os.wait4`, yielding exact wall time, user/system CPU, `ru_maxrss`, page faults, and context switches. A sampler also walks the process tree every 20 ms; reported peak RSS is the larger of `ru_maxrss` and sampled tree RSS.
- **Headless-only.** Scenarios use non-interactive `opencode run --standalone --format json --auto`; TUI startup and interactive key handling are not measured. `--standalone` runs a private server per invocation, so shared background-service startup is intentionally excluded.
- **Tool loop.** The mock requests `write` then `read` on `mock_output.txt`; the suite asserts the file content equals `hello from mock\n`, both tool events complete, and the final reply is `TOOL_OK`.
- **Session continuity.** `continue_2` uses `--continue`; the mock only replies `ALPHA BETA` if the request transcript already carries the previous assistant message containing `ALPHA`. The suite also compares OpenCode session IDs.
- **Streaming numbers.** SSE chunks carry `tok ` 512 times. Throughput uses the OpenCode event-timestamp span and the mock's server-side main-request duration; both include harness transport/parse overhead and are not a real network or GPU benchmark.
- **Hardware sensitivity.** Absolute timings depend on the runner's CPU, kernel, and load. GitHub-hosted `ubuntu-latest` runner generations change over time; use this report for protocol/overhead shape and trend comparison, not as a universal speed ranking.
- **No external model calls.** Tests run against localhost only; no paid API keys are needed and no prompt data leaves the runner.

## Links and raw data

- [Latest results JSON](results/opencode/latest.json)
- [Run history JSONL](results/opencode/history.jsonl)
- [Install metrics JSON](results/opencode/install.json)
- [Measure script](benchmarks/opencode/measure.py)
- [Mock provider](benchmarks/opencode/mock_provider.py)
- [Install script](benchmarks/opencode/install.sh)
- [Report renderer](scripts/render_opencode_report.py)
- [Workflow](.github/workflows/opencode.yml)
- [Project README](README.md)
- [This GitHub Actions run](https://github.com/ribauderie/HarnessAnalysis/actions/runs/50794327070)
- [Workflow runs](https://github.com/ribauderie/HarnessAnalysis/actions/workflows/opencode.yml)
- Raw per-scenario events and mock request logs: `results/opencode/raw/20261221T115106Z/` (uploaded as a workflow artifact, not committed)

---

*Generated 2026-12-21 11:51:22 UTC by `scripts/render_opencode_report.py` for [HarnessAnalysis](https://github.com/ribauderie/HarnessAnalysis).*
