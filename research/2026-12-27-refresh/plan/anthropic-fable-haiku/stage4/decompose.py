#!/usr/bin/env python3
"""Stage 4 step 1 (decompose) + step 2.1 (search plan) artifacts, by hand.

Writes run-dir prompt-decomposition.json + temp/coverage-matrix.md + temp/search-plan.md.
Specifies the report scaffold (headings, levers, word target) so drafters/critics
and run-verify have the artifact they check. Run: python3 -I decompose.py
"""
import json
import pathlib

VAULT = pathlib.Path(__file__).resolve().parent / "hr-vault"
RUN = VAULT / "research" / "runs" / "plan-allowance-anthropic-fable-haiku-334a6a"
(RUN / "temp").mkdir(parents=True, exist_ok=True)

decomp = {
    "sub_questions": [
        "What measured end-user allowance do Fable 5.2 and Haiku 5.5 get on Pro, Max 5x and Max 20x in window 2026-11-27..2026-12-27 (efforts pooled)?",
        "Did Anthropic announce any limit, price, metering, credit or availability change specific to Fable 5.2 or Haiku 5.5 since 2026-12-17?",
        "Is Fable 5.2 available as an included allowance on Pro? Haiku 5.5 included everywhere? Free/Team/Enterprise standing terms?",
        "Does any concordant pair (O86) exist in any cell? What are the per-cell verdicts?",
    ],
    "entities": [
        {"name": "Claude Fable 5.2", "type": "model", "required_fields": ["API price", "plan availability", "eligible reports per tier", "verdict"]},
        {"name": "Claude Haiku 5.5", "type": "model", "required_fields": ["API price", "plan availability", "eligible reports per tier", "verdict"]},
        {"name": "Claude Pro", "type": "plan", "required_fields": ["price", "standing terms", "Fable availability"]},
        {"name": "Claude Max 5x (Max)", "type": "plan", "required_fields": ["price", "standing ratio", "Fable availability"]},
        {"name": "Claude Max 20x (Ultra)", "type": "plan", "required_fields": ["price", "standing ratio", "Fable availability"]},
        {"name": "Claude Free / Team / Enterprise", "type": "plan-scope", "required_fields": ["standing terms", "priced reports"]},
        {"name": "Holiday 2026 2x offer + banked reset", "type": "change", "required_fields": ["dates", "eligibility", "typed record"]},
    ],
    "required_formats": ["per-cell verdict table (eligible reports, O86 pair test, verdict)", "Part A change table with verbatim quotes"],
    "required_sections": ["## 1. Executive Summary", "## 2. Plan Terms and Changes (Part A)", "## 3. End-User Reports (Part B)", "## 4. Per-Cell Verdicts", "## 5. Gaps, Risks and What Would Change the Verdict"],
    "required_section_headings": ["## 1. Executive Summary", "## 2. Plan Terms and Changes (Part A)", "## 3. End-User Reports (Part B)", "## 4. Per-Cell Verdicts", "## 5. Gaps, Risks and What Would Change the Verdict"],
    "time_horizons": ["2026-12-21 partition split", "temporary offer to 2027-01-03"],
    "time_periods": [
        {"period": "2026-11-27..2026-12-27", "type": "reporting-window", "primary_source": "end-user measurement posts (dated, archived)", "issuer": "Anthropic plan users"},
        {"period": "2026-12-21..2027-01-03", "type": "offer-window", "primary_source": "Holiday 2026 promotion help article", "issuer": "Anthropic"},
        {"period": "since 2026-12-17", "type": "freshness", "primary_source": "claude.com/pricing, API pricing, changelog, status page re-reads", "issuer": "Anthropic"},
    ],
    "scope_conditions": [
        "efforts pool (O87)",
        "five-hour never converts (O80/O82)",
        "weekly->monthly x52/12",
        "concordant iff largest lower <= 1.20 x smallest upper (O86)",
        "reset-spanning reading excluded (O112); archived SHA-256 copy required (O165)",
        "Dec-21 limit record splits the partition (O83); post-split readings form a new partition",
        "provider marketing never counts as a measurement",
        "primary-source fetch cap 15 (cardinality rule); thin corpus declared, not padded",
        "window 2026-11-27..2026-12-27; later readings queued",
    ],
    "pipeline_tier": "full",
    "response_format": "structured",
    "citation_style": "wikilink",
}

(RUN / "prompt-decomposition.json").write_text(json.dumps(decomp, indent=2) + "\n", encoding="utf-8")

matrix = """# Coverage matrix (verbatim query phrases -> atomic items)
| Query phrase | Atomic item | Corpus source(s) |
|---|---|---|
| measured allowance Fable 5.2 / Haiku 5.5 on Pro, Max 5x, Max 20x | per-cell eligible reports + O86 | stage1 HN/Bluesky/GitHub sweeps; stage2 GitHub claude-code bodies (#114796/#119320/#114399/#116550/#119769); stage4 fresh sweep |
| any Fable/Haiku-specific limit/price/metering/credit/availability change since 2026-12-17 | Part A freshness verdict | Fable-on-plan article; pricing + API pricing + changelog + status re-reads; holiday promo article |
| Fable included on Pro? Free/Team/Enterprise terms | availability + plan-scope rows | Fable-on-plan article (Pro = credits only); pricing page rows |
| ONE named model, ONE named tier, meter tied to API $/tokens; O112/O165/O83 screens | eligibility screens | carried readings re-test (Huryn/Apprehensive/orwamahmoud); #114796/#119769 screening; all candidates tabulated stage1/2 |
| Reddit venues | r/ClaudeAI, r/ClaudeCode | Arctic Shift DOWN (500/301) stages 1-2; stage-4 retry logged |
"""
(RUN / "temp" / "coverage-matrix.md").write_text(matrix, encoding="utf-8")

plan = """# Search plan (multi-perspective; execution = stages 1-2 archives + stage-4 fresh sweep)

| Atomic item | Search query | Type | Lens | Target |
|---|---|---|---|---|
| allowances per cell | HN "Fable 5.2 weekly limit" / "Haiku 5.5 weekly limit" / "Claude Fable plan limit dollars" | web | breadth | factual |
| allowances per cell | Bluesky "Fable 5.2 weekly limit", "Haiku 5.5 usage limit", "Claude Pro Fable 5.2 usage" | web | breadth | factual |
| allowances per cell | GitHub anthropics/claude-code "Fable 5.2" / weekly-limit Fable / "Haiku 5.5" limit created 2026-11-27..12-27 | code | depth | canonical (primary measurements) |
| Part A changes (Fable/Haiku-specific) | Fable-on-plan article + Holiday 2026 promotion article + pricing/API/changelog/status | provider | depth | canonical (period-pinned primary) |
| Part A changes | HN freshness since 2026-12-17 ("Claude Fable 5.2 limit change December 2026" etc.) | web | breadth | factual |
| discordance arbitrator | second firm Ultra Fable observer (GitHub #114399/#119320 exhaustion posts; Reddit via Arctic) | code/web | adversarial | contrarian |
| Reddit single-model readings | Arctic Shift r/ClaudeAI x Fable 5.2 / Haiku 5.5 / weekly limit | web | breadth | factual (UNREACHED - host down) |
| trackers | Wokey claude-usage-limits; AI Coding Daily | web | breadth | aggregator cross-check only |

Non-HyperResearch search note: `hyperresearch research` returns NO_SEARCH under the builtin provider ("Use your agent's built-in search, then pipe URLs into fetch"); this Pi lane has no WebSearch tool, so URLs came from stage-1/2 API sweeps plus the fresh stage-4 sweep, disclosed here and in stage4/README.md.
"""
(RUN / "temp" / "search-plan.md").write_text(plan, encoding="utf-8")

scaffold = """# Scaffold — plan-allowance-anthropic-fable-haiku-334a6a

## Run config
- vault_tag: plan-allowance-anthropic-fable-haiku-334a6a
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
