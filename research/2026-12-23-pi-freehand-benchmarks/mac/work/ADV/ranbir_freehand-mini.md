# freehand-mini

> **The Bitter Lesson for AI Agent Harnesses** — a clean, ~120-line minimal agent harness inspired by [*Freehand: The Bitter Lesson Comes to Agent Harnesses* (arXiv:2612.02442)](https://arxiv.org/abs/2612.02442), paired with a reproducible A/B benchmark against a traditional multi-tool harness.

```
┌─────────────────────────────────────────────────────────────────────────┐
│                        freehand-mini Agent Loop                         │
│                                                                         │
│   ┌──────────────────────┐        ┌──────────────────────────────────┐  │
│   │  .freehand_transcript│◄──────►│        LLM (Gemini/Claude/GPT)   │  │
│   │  .json (model-owned) │ reload │  • ~200-word prompt.md           │  │
│   └──────────▲───────────┘        │  • 1 tool: bash(cmd, timeout)    │  │
│              │                    └────────────────┬─────────────────┘  │
│              │ model can prune                     │ tool_call          │
│              │ its own context                     ▼                    │
│   ┌──────────┴───────────┐        ┌──────────────────────────────────┐  │
│   │   BashTool (shell /  │◄───────┤   Per-Turn Resource Meter        │  │
│   │   optional Docker)   │ output │   turn | ctx (cached%) | $ | s   │  │
│   └──────────────────────┘        └──────────────────────────────────┘  │
└─────────────────────────────────────────────────────────────────────────┘
```

## Why This Repo Exists

Most AI agent frameworks ship with thousands of lines of scaffolding:
- Long prescriptive system prompts (*"always plan first, always read before editing..."*)
- Dozens of narrow preset tools (`list_dir`, `read_file`, `grep_search`, ...)
- Hardcoded command timeouts (e.g. 30s)
- Automatic sliding-window context compaction that silently drops clues and busts prompt caches

The **Freehand** paper (`arXiv:2612.02442`) argues that while these training wheels act as a **crutch** for weaker models, they become a **cage** for frontier models. Stripping the harness down to **one shell tool, model-editable memory (`transcript.json`), and a live resource meter** beat vendor-built harnesses across 5 benchmarks while cutting costs nearly in half.

This repository lets you **inspect the pattern in ~120 lines of readable Python** and **run your own A/B test** (`FreehandAgent` vs. `BloatedAgent`) across both small and frontier models.

## Quickstart

Zero external dependencies are required for tests and offline `--dry-run` evals:

```bash
# 1. Run unit & end-to-end tests
PYTHONPATH=src python3 -m unittest discover -s tests -v

# 2. Run the offline A/B benchmark dry-run
PYTHONPATH=src python3 -m freehand_mini.cli ab --dry-run --output results.json

# 3. Print Markdown summary table (and optional Pareto chart if matplotlib is installed)
PYTHONPATH=src python3 -m freehand_mini.evals.plot_pareto results.json
```

### Running with Live Frontier / Local Models

Install the optional `litellm` extra (supports Gemini, Claude, OpenAI, OpenRouter, Ollama):

```bash
pip install -e ".[llm,plot]"

# Run a single task with the minimal Freehand harness
export GEMINI_API_KEY=...
freehand-mini run "Find the bug in calc.py and fix it" --model gemini/gemini-2.5-pro

# Run an A/B benchmark comparing a frontier model vs. a smaller model
freehand-mini ab --models gemini/gemini-2.5-pro gemini/gemini-2.5-flash --output results.json
python3 -m freehand_mini.evals.plot_pareto results.json --out pareto.png
```

> **Security Note:** By default, `BashTool` runs commands locally in the target workspace. For untrusted tasks or live evals, pass `--docker-image python:3.12-slim` to isolate execution inside a disposable container.

## Repository Layout

```
src/freehand_mini/
├── prompt.md          # ~200-word minimal runtime description
├── agent.py           # FreehandAgent (~120 LOC minimal loop)
├── shell.py           # Single `bash` tool with model-chosen dynamic timeouts
├── transcript.py      # Model-editable transcript.json with corruption recovery
├── meter.py           # Per-turn telemetry meter (tokens, cache %, $, elapsed time)
├── bloated_agent.py   # Traditional 6-tool / 30s-timeout / auto-compacting baseline
├── llm.py             # LiteLLM wrapper + deterministic ScriptedMockLLM
├── cli.py             # `freehand-mini run` and `freehand-mini ab`
└── evals/
    ├── tasks.py       # 5 verifiable CLI/coding tasks with temp workspaces
    ├── run_ab.py      # A/B runner (Minimal vs. Bloated)
    └── plot_pareto.py # Markdown table + Pass Rate vs. Cost Pareto chart
```

## Reference

- *Freehand: The Bitter Lesson Comes to Agent Harnesses* — [arXiv:2612.02442](https://arxiv.org/abs/2612.02442)
- Richard Sutton, [*The Bitter Lesson*](http://www.incompleteideas.net/IncIdeas/BitterLesson.html) (2019)

## License

MIT
