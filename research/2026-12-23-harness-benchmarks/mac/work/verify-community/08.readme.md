# HarnessAnalysis

Benchmarking AI coding harnesses under GitHub Actions — install cost, startup, protocol
overhead, tool execution, streaming throughput, memory, and disk footprint, measured
against a deterministic local mock provider.

## Reports

| Harness | Report | Workflow | Status |
|---|---|---|---|
| OpenCode | [OPENCODE.md](OPENCODE.md) | [`.github/workflows/opencode.yml`](.github/workflows/opencode.yml) | Active |
| Claude Code | Planning | — | Planned |
| Codex | Planning | — | Planned |
| Cursor CLI | Planning | — | Planned |
| Aider | Planning | — | Planned |
| Gemini CLI | Planning | — | Planned |

The OpenCode report is regenerated on every benchmark run and committed back to `main`
by `github-actions[bot]`. History accumulates in
[`results/opencode/history.jsonl`](results/opencode/history.jsonl), raw results live in
[`results/opencode/latest.json`](results/opencode/latest.json), and raw per-run event logs
are uploaded as workflow artifacts.

## What is measured

- **Install:** installer download time/bytes, install execution time, binary size and SHA-256, version.
- **Headless runs:** cold vs warm `opencode run --standalone --format json --auto` wall time, exit code, JSON event counts, event span, session IDs, stdout/stderr size.
- **Request anatomy:** title-generation request vs main agent requests, request offsets, time-to-first-byte, body sizes, message/tool counts, offered tools, transcript growth across tool turns.
- **Tool execution:** write + read round trip, per-tool duration, status, output previews, file-content assertion.
- **Tokens:** OpenCode-reported input/output/reasoning/cache tokens and cost, plus scripted mock usage.
- **Streaming:** 512-token SSE stream throughput on both the event clock and the mock server clock.
- **Latency sanity:** injected 250 ms provider delay vs warm baseline delta.
- **Sessions:** `--continue` continuity verified by mock transcript inspection and session ID comparison.
- **CLI commands:** `--version`, `--help`, `models`, `debug paths`, `stats --json` wall time and RSS.
- **Server API:** `opencode serve` startup to HTTP 200 on `/api/info`, memory while serving, clean shutdown.
- **Resources:** exact `wait4` child rusage (user/system CPU, `ru_maxrss`, page faults, context switches), sampled process-tree RSS, isolated profile disk usage and largest files.

## How it works

Each harness has a workflow that runs on `ubuntu-latest` (plus weekly schedule and manual
dispatch), installs the harness from its official installer, runs a Python benchmark suite
against a deterministic local OpenAI-compatible mock provider, renders a Markdown report,
uploads raw artifacts, and commits the updated report + compact JSON history back to the
repository.

Benchmarks isolate `HOME` and all `XDG_*` directories per run, so machine-global plugins,
skills, MCP servers, and stored credentials cannot influence results. No external model
API is called during the benchmark.

## Repository layout

```text
.
├── README.md
├── OPENCODE.md                         # generated OpenCode report
├── .github/workflows/opencode.yml      # benchmark workflow
├── benchmarks/opencode/
│   ├── install.sh                      # official installer wrapper + metrics
│   ├── mock_provider.py                # deterministic OpenAI-compatible mock
│   └── measure.py                      # scenario runner + resource/disk accounting
├── scripts/render_opencode_report.py   # latest.json + history.jsonl -> OPENCODE.md
└── results/opencode/
    ├── install.json                    # latest install metrics
    ├── latest.json                     # latest full benchmark data
    ├── history.jsonl                   # one summary line per run
    └── raw/<run>/                      # artifact only, git-ignored
```

## Run locally

Linux is required (`wait4`, `/proc` sampling, process groups).

```bash
bash benchmarks/opencode/install.sh
python3 benchmarks/opencode/measure.py
python3 scripts/render_opencode_report.py
```

To benchmark an existing OpenCode binary without reinstalling:

```bash
python3 benchmarks/opencode/measure.py --binary "$(command -v opencode)"
python3 scripts/render_opencode_report.py
```

`measure.py` exits non-zero if any scenario assertion fails, but still writes results and
history so the report can show the failure.

## Adding a harness

1. Create `benchmarks/<harness>/` with an installer wrapper, deterministic mock provider,
   and measurement script following the OpenCode layout.
2. Render a `<HARNESS>.md` report into the repository root from committed JSON results.
3. Add `.github/workflows/<harness>.yml` with a write `contents` permission, concurrency
   group, artifact upload, and a results commit using `[skip ci]` plus `paths` filters to
   avoid loops.
4. Add the harness to the table above.

Keep the scenario contract consistent across harnesses (simple reply, tool loop, token
stream, injected delay, session continuation, CLI timing, server/API startup where
applicable) so reports stay comparable.
