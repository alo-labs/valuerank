# Scaffold — plan-allowance-model-evidence-e73309 (PRIVATE; never in final report)

## User Prompt (VERBATIM — gospel)

See `research/runs/plan-allowance-model-evidence-e73309/query.md` (byte-exact copy of `research/prompt.txt` below the frontmatter). Summary pointer only — the file is canonical.

## Run config

- vault_tag: plan-allowance-model-evidence-e73309
- query_file_path: research/runs/plan-allowance-model-evidence-e73309/query.md
- source: research/prompt.txt (wrapped run; prompt.txt is gospel)
- tier: full (user-specified in invocation args; step 1 records it)
- gear: full (55–80 sources)
- as-of date: 2026-12-02
- modality: **collect** (enumerative per-cell evidence tables, with a light compare element in per-cell verdicts)

## Modality rationale

The brief asks for enumerated, sourced rows (Part A plan-change table, Part B end-user report table) and a per-cell verdict line. It explicitly forbids estimation/extrapolation. That is a collect task: per-entity coverage with named fields. Argumentative density applies only to the evidentiary assessment (eligibility flags, independence, reliability), not to a thesis.

## Wrapper requirements (binding, separate from the query)

- "Stage folder" = this run workspace `research/runs/plan-allowance-model-evidence-e73309/`.
- Archive: every page relied on saved raw (bytes as fetched) under `archive/` with `archive/MANIFEST.tsv` (columns: URL, fetch time UTC, SHA-256, bytes). If not byte-exact, say so.
- Output: `README.md` in the stage folder containing: method and volume (queries, sources swept), reached / not reached, Part A table, Part B table (one row per report, with flags), per-cell verdict line ("N independent eligible reports; values ...").
- Pipeline final report also at `research/notes/final_report_plan-allowance-model-evidence-e73309.md`; README.md will be a copy of the shipped report (plus pointer) — both inside allowed areas.
- Citation format: every claim with URL **and date**.
- "not found" where nothing found. No estimation / extrapolation / conversion; arithmetic shown separately and labelled.
- Forbidden writes: `valuerank/`, `tests/`, `data/`, any draft (of the ValueRank system). Write only inside stage folder (plus hyperresearch vault internals the pipeline requires: research/notes, .hyperresearch db).
- Never print/store cookies, tokens, credentials. Never automate logins / Cloudflare / captchas → queue as escalation, move on. Run non-interactive: escalations needing a human → `run block --on human-challenges` and continue.

## Cells (10 model×surface groupings)

1. GPT-6.2 Sol × ChatGPT Plus / Pro 100 / Pro 200 / Pro 500
2. GPT-6.2 Astra × same
3. Gemini 4 Neon × Google AI Pro / Ultra 5x / Ultra 20x × (Antigravity, Gemini app)
4. Gemini 4 Carbon × same
5. Muse Ember × Muse Code Everyday / High / Power / Maximum

## Tier rationale

Tier: **full** (user-specified, and independently justified). Part B requires a deep sweep of gray-web venues (forums, social, GitHub issues, Chinese communities) for very recent models where evidence is sparse and contested, and eligibility judgments (single model, single tier, measured vs derived, independence) are adversarial in nature — exactly what critics and depth investigation catch. Response format is structured (tables + verdict lines), register survey.
