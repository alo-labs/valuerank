#!/usr/bin/env python3
"""Stage 4 step 1 (decompose) + 2.1 (search plan) artifacts, by hand.
Run: python3 -I decompose.py"""
import json, pathlib
VAULT = pathlib.Path(__file__).resolve().parent / "hr-vault"
RUN = VAULT / "research" / "runs" / "plan-allowance-kimi-eb57d3"
(RUN/"temp").mkdir(parents=True, exist_ok=True)
decomp = {
  "sub_questions": [
    "What measured end-user allowance does Kimi K3.1 Pro get on legacy Moderato/Allegretto/Allegro/Vivace and new Plus/Pro/Max/Ultra in window 2026-11-27..2026-12-27 (efforts pooled, post-removal partition)?",
    "Did Kimi announce any limit, price, metering, credit or availability change since 2026-12-17, including dating the weekly-quota removal?",
    "Is K3.1 Pro on each plan (thresholds)? Below-threshold tiers Andante/Go?",
    "Does any concordant pair (O86) exist in any cell? Per-cell verdicts?"
  ],
  "entities": [
    {"name":"Kimi K3.1 Pro","type":"model","required_fields":["API price basis","plan availability per tier","eligible reports per tier","verdict"]},
    {"name":"Legacy plans (Andante/Moderato/Allegretto/Allegro/Vivace)","type":"plan","required_fields":["Kimi Code access","K3.1 Pro threshold","weekly-removal effect"]},
    {"name":"New plans (Go/Plus/Pro/Max/Ultra)","type":"plan","required_fields":["Kimi Code access","K3.1 Pro threshold","weekly-removal effect"]},
    {"name":"Weekly quota removal","type":"change","required_fields":["exact wording","date bracket","typed record"]},
    {"name":"Monthly shared credit pool + 5-hour window","type":"meter","required_fields":["refresh/no-rollover","shared across features"]}
  ],
  "required_formats":["per-cell verdict table (eligible reports, O86 pair test, verdict)","Part A change table with verbatim quotes"],
  "required_sections":["## 1. Executive Summary","## 2. Plan Terms and Changes (Part A)","## 3. End-User Reports (Part B)","## 4. Per-Cell Verdicts","## 5. Gaps, Risks and What Would Change the Verdict"],
  "required_section_headings":["## 1. Executive Summary","## 2. Plan Terms and Changes (Part A)","## 3. End-User Reports (Part B)","## 4. Per-Cell Verdicts","## 5. Gaps, Risks and What Would Change the Verdict"],
  "time_horizons":["2026-12-13 snapshot","removal bracket to 2026-12-26"],
  "time_periods":[
    {"period":"2026-11-27..2026-12-27","type":"reporting-window","primary_source":"end-user measurement posts (dated, archived)","issuer":"Kimi plan users"},
    {"period":"2026-12-13..2026-12-26","type":"change-bracket","primary_source":"Wayback snapshot 2026-12-13 vs current membership page","issuer":"Kimi"},
    {"period":"since 2026-12-17","type":"freshness","primary_source":"membership/help/whats-new/error-ref re-reads","issuer":"Kimi"}
  ],
  "scope_conditions":["efforts pool (O87)","five-hour never converts (O80/O82)","weekly->monthly x52/12","concordant iff largest lower <= 1.20 x smallest upper (O86)](/agentmemory)"],
  "pipeline_tier":"full",
  "response_format":"structured"
}
# fix scope conditions (typo guard)
decomp["scope_conditions"]=["efforts pool (O87)","five-hour never converts (O80/O82)","weekly->monthly x52/12","concordant iff largest lower <= 1.20 x smallest upper (O86)","reset-spanning excluded (O112); archived SHA-256 copy required (O165); post-change partition (O83/O84)","provider marketing never counts as a measurement","primary-source fetch cap 15; thin corpus declared, not padded","window 2026-11-27..2026-12-27; later readings queued"]
(RUN/"prompt-decomposition.json").write_text(json.dumps(decomp,indent=2)+"\n",encoding="utf-8")
matrix = """# Coverage matrix (verbatim query phrases -> atomic items)
| Query phrase | Atomic item | Corpus source(s) |
|---|---|---|
| measured K3.1 Pro allowance per Kimi plan in window | per-cell eligible reports + O86 | stage1 HN/Bluesky/GitHub/Bing/V2EX/Bilibili sweeps; stage2 GitHub bodies; stage4 fresh sweep |
| weekly quota removal date/wording; any change since 2026-12-17 | Part A typed record | membership page (current + Wayback 2026-12-13); help page; What's New; error reference (stale line) |
| K3.1 Pro on each plan? | thresholds | membership table; What's New 2026-10-23 |
| ONE model, ONE tier, meter tied to API $/tokens; O112/O165/O84 screens | eligibility | HN resale + GitHub #6318/#6597 screening |
| Reddit/CN venues | r/kimi, r/LocalLLaMA, LINUX DO, Zhihu, X | Arctic 500/301; LINUX DO/Zhihu 403; X shell — unreached, declared |
"""
(RUN/"temp"/"coverage-matrix.md").write_text(matrix,encoding="utf-8")
plan = """# Search plan (execution = stages 1-2 archives + stage-4 fresh sweep)

| Atomic item | Search query | Type | Lens | Target |
|---|---|---|---|---|
| allowances per cell | HN "Kimi Code weekly quota" / "Kimi K3.1 Pro limit" / "Kimi membership 5-hour" / "Kimi Code Allegro" / "quota dollars tokens" | web | breadth | factual |
| allowances per cell | Bluesky "Kimi Code weekly quota" / "K3.1 Pro usage limit" / "5-hour limit" | web | breadth | factual |
| allowances per cell | GitHub MoonshotAI kimi-code/kimi-cli quota issues, bodies read (#6318, #6597) | code | depth | canonical |
| Part A changes | membership page + Wayback snapshots + help page + What's New + error reference + FAQ | provider | depth | canonical |
| Part A dating | Wayback CDX + 2026-10-23/10-28/12-13 snapshots | provider | depth | canonical (bracket) |
| Reddit/CN readings | Arctic Shift r/kimi r/LocalLLaMA; LINUX DO; Zhihu; V2EX; Bilibili; X | web | breadth | factual (mostly UNREACHED) |

Non-HyperResearch search note: `hyperresearch research` returns NO_SEARCH under the builtin provider; this Pi lane has no WebSearch tool, so URLs came from stage-1/2 API sweeps plus the fresh stage-4 sweep, disclosed here and in stage4/README.md.
"""
(RUN/"temp"/"search-plan.md").write_text(plan,encoding="utf-8")
scaffold = """# Scaffold — plan-allowance-kimi-eb57d3

## Run config
- vault_tag: plan-allowance-kimi-eb57d3
- profile: full (steps 1,2,3,4,5,6,7,8,9,10,11,12,13,14,14.5,15,16)
- modality: structured (wikilink citations to vault notes)
- browser-fetcher role: SKIPPED (no real browser; escalation queue 0)
- primary-source fetch cap: 15 (cardinality rule)

## Levers
- required headings: ## 1. Executive Summary / ## 2. Plan Terms and Changes (Part A) / ## 3. End-User Reports (Part B) / ## 4. Per-Cell Verdicts / ## 5. Gaps, Risks and What Would Change the Verdict
- target length: 2000-4000 words (structured; verify tolerance applies)
"""
(RUN/"scaffold.md").write_text(scaffold,encoding="utf-8")
print("wrote prompt-decomposition.json, scaffold.md, temp/coverage-matrix.md, temp/search-plan.md")
