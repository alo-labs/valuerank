#!/usr/bin/env python3
"""Stage 4 step 1 (decompose) + 2.1 (search plan) artifacts, by hand.
Writes prompt-decomposition.json + scaffold.md + temp/coverage-matrix.md + temp/search-plan.md.
Adapted from anthropic-56/stage4/decompose.py (response_format as string per template repair note).
Run: python3 -I decompose.py"""
import json
import pathlib

VAULT = pathlib.Path(__file__).resolve().parent / "hr-vault"
RUN = VAULT / "research" / "runs" / "plan-allowance-opencode-go-16590c"
(RUN / "temp").mkdir(parents=True, exist_ok=True)

decomp = {
    "sub_questions": [
        "What measured end-user allowance do GPT-6 Luna, Muse Ember 1.1 and the disputed Tencent Hy4 Flash row get on OpenCode Go, Go Plus and Go Teams in window 2026-11-27..2026-12-27 (efforts pooled)?",
        "Did OpenCode Go change any limit, price, metering or availability term since 2026-12-17?",
        "Is the API row hy4-flash (Hy4.1 flash, 2026-11-30) the AA cohort model Tencent Hy4 Flash?",
        "Does any concordant pair (O86) exist in any cell? What are the per-cell verdicts?",
    ],
    "entities": [
        {"name": "GPT-6 Luna", "type": "model", "required_fields": ["API price", "Go limits per plan", "eligible reports per tier", "verdict"]},
        {"name": "Muse Ember 1.1", "type": "model", "required_fields": ["API price", "Go limits per plan", "region caveat", "eligible reports per tier", "verdict"]},
        {"name": "Tencent Hy4 Flash / Hy4.1 flash row", "type": "model-dispute", "required_fields": ["identity evidence", "O8 disposition", "eligible reports"]},
        {"name": "OpenCode Go / Go Plus / Go Teams", "type": "plan", "required_fields": ["price", "5-hour/weekly shares", "per-model limits"]},
        {"name": "Tracker tooling (t3code/OpenUsage/plugins)", "type": "candidate", "required_fields": ["what it measures", "eligibility screen"]},
    ],
    "required_formats": ["per-cell verdict table (eligible reports, O86 pair test, verdict)", "Part A change table with verbatim quotes"],
    "required_sections": ["## 1. Executive Summary", "## 2. Plan Terms and Changes (Part A)", "## 3. End-User Reports (Part B)", "## 4. Per-Cell Verdicts", "## 5. Gaps, Risks and What Would Change the Verdict"],
    "required_section_headings": ["## 1. Executive Summary", "## 2. Plan Terms and Changes (Part A)", "## 3. End-User Reports (Part B)", "## 4. Per-Cell Verdicts", "## 5. Gaps, Risks and What Would Change the Verdict"],
    "time_horizons": ["2026-12-16 Ember addition", "2026-12-17 freshness cutoff"],
    "time_periods": [
        {"period": "2026-11-27..2026-12-27", "type": "reporting-window", "primary_source": "end-user measurement posts (dated, archived)", "issuer": "OpenCode Go users"},
        {"period": "since 2026-12-17", "type": "freshness", "primary_source": "Go docs + model-list API re-reads (2026-11-26, 2026-12-26, 2026-12-27)", "issuer": "OpenCode"},
    ],
    "scope_conditions": [
        "efforts pool (O87)",
        "five-hour never converts (O80/O82)",
        "weekly->monthly x52/12",
        "concordant iff largest lower <= 1.20 x smallest upper (O86)",
        "reset-spanning reading excluded (O112); archived SHA-256 copy required (O165)",
        "provider-published quotas are terms, never measurements",
        "primary-source fetch cap 15 (cardinality rule); thin corpus declared, not padded",
        "window 2026-11-27..2026-12-27; later readings queued",
    ],
    "pipeline_tier": "full",
    "response_format": "structured",
}

(RUN / "prompt-decomposition.json").write_text(json.dumps(decomp, indent=2) + "\n", encoding="utf-8")

matrix = """# Coverage matrix (verbatim query phrases -> atomic items)
| Query phrase | Atomic item | Corpus source(s) |
|---|---|---|
| measured allowance GPT-6 Luna / Ember 1.1 / Hy4 row on Go, Go Plus, Go Teams | per-cell eligible reports + O86 | stage1 HN/Bluesky/GitHub sweeps; stage2 opened candidates; stage4 fresh sweep |
| any limit/price/metering/availability change since 2026-12-17 | Part A typed records | Go docs.md; model-list API three-read comparison; sst/opencode releases scan |
| is hy4-flash the cohort Tencent Hy4 Flash? | O8 identity dispute | API row (Hy4.1 flash, 2026-11-30) vs AA page title; Bluesky rename note |
| ONE named cohort model, ONE named Go tier, meter tied to API $/tokens; O112/O165 screens | eligibility screens | tracker candidates tabulated stage1/2 |
| Reddit venues | r/opencode, r/ClaudeAI | Arctic Shift DOWN (500) stages 1-2; stage-4 retry logged |
"""
(RUN / "temp" / "coverage-matrix.md").write_text(matrix, encoding="utf-8")

plan = """# Search plan (multi-perspective; execution = stages 1-2 archives + stage-4 fresh sweep)

| Atomic item | Search query | Type | Lens | Target |
|---|---|---|---|---|
| allowances per cell | HN "OpenCode Go weekly limit" / "OpenCode Go Muse Ember" / model-named queries | web | breadth | factual |
| allowances per cell | Bluesky "OpenCode Go weekly limit", "GPT-6 Luna OpenCode Go" | web | breadth | factual |
| allowances per cell | GitHub "OpenCode Go" limit/weekly created in window; 6 bodies opened | code | depth | canonical (primary measurements) |
| Part A changes | Go docs + model-list API re-reads; sst/opencode releases scan | provider | depth | canonical (period-pinned primary) |
| Hy4 identity | API hy4-flash row vs AA Tencent Hy4 Flash page; rename post | web | adversarial | contrarian |
| Reddit single-model readings | Arctic Shift r/opencode x OpenCode Go | web | breadth | factual (UNREACHED - host down) |

Non-HyperResearch search note: `hyperresearch research` returns NO_SEARCH under the builtin provider; this Pi lane has no WebSearch tool, so URLs came from stage-1/2 API sweeps plus the fresh stage-4 sweep, disclosed here and in stage4/README.md.
"""
(RUN / "temp" / "search-plan.md").write_text(plan, encoding="utf-8")

scaffold = """# Scaffold — plan-allowance-opencode-go-16590c

## Run config
- vault_tag: plan-allowance-opencode-go-16590c
- profile: full (steps 1,2,3,4,5,6,7,8,9,10,11,12,13,14,14.5,15,16)
- modality: structured (wikilink citations to vault notes)
- browser-fetcher role: SKIPPED (no real browser; escalation queue 0)
- primary-source fetch cap: 15 (cardinality rule)

## Levers (rendered as shim files under run/shims/ at finish by the pipeline; declared here)
- required headings: ## 1. Executive Summary / ## 2. Plan Terms and Changes (Part A) / ## 3. End-User Reports (Part B) / ## 4. Per-Cell Verdicts / ## 5. Gaps, Risks and What Would Change the Verdict
- target length: 2000-4000 words (structured; verify tolerance applies)
"""
(RUN / "scaffold.md").write_text(scaffold, encoding="utf-8")
print("wrote prompt-decomposition.json, scaffold.md, temp/coverage-matrix.md, temp/search-plan.md")
