"""Committed Bug Hunt board name map for Plan pricing (Advisor point 4).

Each live board base name maps to its family label and its base route model id
(the unsuffixed route id for the model, or its own id when no route record names
the model). Model first, then effort: a cohort configuration is matched by
family + effort in ``planpricing``; otherwise the base id (or an effort-suffixed
route id where one exists) is priced at model level (O87/O89). Seeded from
``exact_match.TB4_BASE_NAMES`` and extended to every board name, so a new board
name is unmapped and the build can stop when it resembles a routed family.
No sibling-version transfer: GPT-6.3 Astra, GPT-5.6 Terra, Haiku 4.5 and the
undated/1214 DeepSeek flashes keep their own ids and stay unpriced until a
route record names them (Advisor point 6).
"""

from __future__ import annotations

# board base name -> (family label, base route model id)
BUG_HUNT_NAMES: dict[str, tuple[str, str]] = {
    "DeepSeek V4-Flash": ("DeepSeek V4-Flash", "deepseek-v4-flash"),
    "DeepSeek V4-Pro": ("DeepSeek V4-Pro", "deepseek-v4-pro"),
    "DeepSeek V4.1 Flash": ("DeepSeek V4.1 Flash", "deepseek-v4-1-flash"),
    "DeepSeek V4.1 Flash 1017": ("DeepSeek V4.1 Flash 1017", "deepseek-v4-1-flash-1017"),
    "DeepSeek V4.1 Flash 1214": ("DeepSeek V4.1 Flash 1214", "deepseek-v4-1-flash-1214"),
    "Ergo 1.0": ("Ergo 1.0", "ergo-1-0"),
    "Fable 5": ("Claude Fable 5", "claude-fable-5"),
    "Fable 5.1": ("Claude Fable 5.1", "claude-fable-5-1"),
    "Fable 5.2": ("Claude Fable 5.2", "claude-fable-5-2"),
    "GLM-5.3": ("GLM-5.3", "glm-5.3"),
    "GLM-5.3 Flash": ("GLM-5.3 Flash", "glm-5.3-flash"),
    "GLM-5.4": ("GLM-5.4", "glm-5.4"),
    "GPT-5.6 Luna": ("GPT-5.6 Luna", "gpt-5.6-luna"),
    "GPT-5.6 Sol": ("GPT-5.6 Sol", "gpt-5.6-sol"),
    "GPT-5.6 Terra": ("GPT-5.6 Terra", "gpt-5.6-terra"),
    "GPT-6 Astra": ("GPT-6 Astra", "gpt-6-astra"),
    "GPT-6 Luna": ("GPT-6 Luna", "gpt-6-luna"),
    "GPT-6 Sol": ("GPT-6 Sol", "gpt-6-sol"),
    "GPT-6.1 Sol": ("GPT-6.1 Sol", "gpt-6.1-sol"),
    "GPT-6.1 Terra": ("GPT-6.1 Terra", "gpt-6.1-terra"),
    "GPT-6.2 Astra": ("GPT-6.2 Astra", "gpt-6.2-astra"),
    "GPT-6.2 Sol": ("GPT-6.2 Sol", "gpt-6.2-sol"),
    "GPT-6.3 Astra": ("GPT-6.3 Astra", "gpt-6.3-astra"),
    "Tencent Hy4 Flash": ("Tencent Hy4 Flash", "tencent-hy4-flash"),  # E4a: chart-bare family; page effort high recorded in exact_match
    "Gemini 3.7 Flash": ("Gemini 3.7 Flash", "gemini-3.7-flash"),
    "Gemini 3.8 Flash": ("Gemini 3.8 Flash", "gemini-3.8-flash"),
    "Gemini 4 Argon": ("Gemini 4 Argon", "gemini-4-argon"),
    "Gemini 4 Carbon": ("Gemini 4 Carbon", "gemini-4-carbon"),
    "Gemini 4 Hydrogen": ("Gemini 4 Hydrogen", "gemini-4-hydrogen"),
    "Gemini 4 Neon": ("Gemini 4 Neon", "gemini-4-neon"),
    "Gemma 4 31B": ("Gemma 4 31B", "gemma-4-31b"),
    "Gemma 4 31B 4-bit": ("Gemma 4 31B 4-bit", "gemma-4-31b-4-bit"),
    "Grok 4.5": ("Grok 4.5", "grok-4.5"),
    "Grok 4.6": ("Grok 4.6", "grok-4.6"),
    "Grok 4.7": ("Grok 4.7", "grok-4.7"),
    "Haiku 4.5": ("Claude Haiku 4.5", "claude-haiku-4-5"),
    "Haiku 5.5": ("Claude Haiku 5.5", "claude-haiku-5-5"),
    "Hy4 Preview": ("Hy4 Preview", "hy4-preview"),
    "Kimi K3": ("Kimi K3", "kimi-k3"),
    "Kimi K3.1 Pro": ("Kimi K3.1 Pro", "kimi-k3-1-pro"),
    "MiMo-V2.6-Flash": ("MiMo-V2.6-Flash", "mimo-v2-6-flash"),
    "MiMo-V2.6-Pro": ("MiMo-V2.6-Pro", "mimo-v2-6-pro"),
    "MiniMax M4": ("MiniMax M4", "minimax-m4"),
    "Mistral Large 4": ("Mistral Large 4", "mistral-large-4"),
    "Muse Ember 1.1": ("Muse Ember 1.1", "muse-ember-1-1"),
    "Muse Spark 1.2": ("Muse Spark 1.2", "muse-spark-1-2"),
    "Muse Spark 1.3": ("Muse Spark 1.3", "muse-spark-1-3"),
    "Muse Wonder 1.0": ("Muse Wonder 1.0", "muse-wonder-1-0"),
    "Muse Wonder Full 1.0": ("Muse Wonder Full 1.0", "muse-wonder-full-1-0"),
    "Opus 4.8": ("Claude Opus 4.8", "claude-opus-4.8"),
    "Opus 5": ("Claude Opus 5", "claude-opus-5"),
    "Opus 5.5": ("Claude Opus 5.5", "claude-opus-5-5"),
    # WBS 1.4 (2026-12-27 cohort): Bug Hunt lists Claude Opus 5.6 and Sonnet 5.6 at every effort (Claude Code).
    "Opus 5.6": ("Claude Opus 5.6", "claude-opus-5-6"),
    "Sonnet 5.6": ("Claude Sonnet 5.6", "claude-sonnet-5-6"),
    "Ox Alpha (stealth)": ("Ox Alpha (stealth)", "ox-alpha-stealth"),
    "Pareto (ex-Union Alpha)": ("Pareto (ex-Union Alpha)", "pareto-ex-union-alpha"),
    "Qwen3.8-27B": ("Qwen3.8-27B", "qwen3.8-27b"),
    "Qwen3.8-27B 8-bit": ("Qwen3.8-27B 8-bit", "qwen3.8-27b-8-bit"),
    "Qwen3.8-Flash": ("Qwen3.8-Flash", "qwen3.8-flash"),
    "Qwen3.8-Max": ("Qwen3.8-Max", "qwen3.8-max"),
    "Sonnet 5": ("Claude Sonnet 5", "claude-sonnet-5"),
    "Sonnet 5.5": ("Claude Sonnet 5.5", "claude-sonnet-5-5"),
    "gpt-oss-120b": ("gpt-oss-120b", "gpt-oss-120b"),
    "gpt-oss-20b": ("gpt-oss-20b", "gpt-oss-20b"),
}

EFFORTS = ("low", "medium", "high", "xhigh", "max", "persistent")  # E4a: persistent is its own configuration

# Terminal-Bench 4.1 board-only base names (the bases its map does not already carry, above). Same
# committed map, so any future stand-alone benchmark page prices through the shared helper with its
# own name map merged in the same shape (base name -> (family label, base route model id)). Ids with
# no route record stay unpriced until a route names them (no sibling-version transfer).
TB4_NAMES: dict[str, tuple[str, str]] = {
    "Beam 1.0": ("Beam 1.0", "beam-1-0"),
    "Copilot Fusion": ("Copilot Fusion", "copilot-fusion"),
    "DeepSeek V4 Pro 0813": ("DeepSeek V4 Pro 0813", "deepseek-v4-pro-0813"),
    "Ember-1": ("Ember-1", "ember-1"),
    "GLM-5.3-Flash": ("GLM-5.3 Flash", "glm-5.3-flash"),
    "GPT-5.4 Mini": ("GPT-5.4 Mini", "gpt-5.4-mini"),
    "Gemini 3.1 Pro": ("Gemini 3.1 Pro", "gemini-3-1-pro"),
    "Hy4": ("Hy4", "hy4"),
    "Hy4 Flash": ("Tencent Hy4 Flash", "tencent-hy4-flash"),  # E4a: tbench.ai base name for Tencent Hy4 Flash
    "Inkling": ("Inkling", "inkling"),
    "Inkling Small": ("Inkling Small", "inkling-small"),
    "Inkling Small 2": ("Inkling Small 2", "inkling-small-2"),
    "MiMo V2.6 Flash": ("MiMo-V2.6-Flash", "mimo-v2-6-flash"),
    "MiMo V2.6 Pro": ("MiMo-V2.6-Pro", "mimo-v2-6-pro"),
    "MiniMax M3": ("MiniMax M3", "minimax-m3"),
    "Muse Ember": ("Muse Ember", "muse-ember"),
    "Muse Wonder": ("Muse Wonder", "muse-wonder"),
    "Nemotron 3.5 Super VL": ("Nemotron 3.5 Super VL", "nemotron-3-5-super-vl"),
    "Qwen3.8-Max-0902": ("Qwen3.8-Max", "qwen3.8-max"),
    "Qwen4 Max": ("Qwen4 Max", "qwen4-max"),
}

# The Terminal-Bench page's merged map: every Bug Hunt entry (identical pricing for shared bases)
# plus its own board-only names.
TERMINAL_BENCH_NAMES: dict[str, tuple[str, str]] = {**BUG_HUNT_NAMES, **TB4_NAMES}
