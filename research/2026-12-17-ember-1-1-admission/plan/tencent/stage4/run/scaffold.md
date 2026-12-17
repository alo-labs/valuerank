# Scaffold — tencent-hy4flash-allowance-76467f (PRIVATE, never in final report)

## Run config
- vault_tag: tencent-hy4flash-allowance-76467f
- profile: full (run init done by setup)
- query_file_path: research/runs/tencent-hy4flash-allowance-76467f/query.md
- modality: collect (enumerative coverage, per-tier/per-cell named fields; Part A terms + Part B reports + per-cell verdicts)
- vault: /Users/shafqat/projects/valuerank-ember11/e3-tencent/hr-vault
- repo output: /Users/shafqat/projects/valuerank-ember11/e3-tencent/repo/research/2026-12-17-ember-1-1-admission/plan/tencent/stage4/ (archive/, README.md, final_report.md, run/)

## User Prompt (VERBATIM — gospel)
# HyperResearch query — Tencent Hy4 Flash Token Plan allowances (as of 2026-12-17opinions)

Answer independently, from live fetches archived byte-exact with SHA-256 manifests:
1. Part A: Tencent Cloud Token Plan Personal tiers (intl USD and China CNY): prices, credits/month, models per tier, credit deduction coefficients for Hy4 flash (list + all promotions with exact Beijing-time windows), quota refresh/forfeit rules, and every limit/price/metering/availability change since 2026-11-26 (typed, with verbatim quotes). Flag any Hy4-flash-specific change vs other-model changes (e.g. DeepSeek discontinuations).
2. Part B: End-user reports dated 2026-11-17 to 2026-12-17 tying a Token Plan credit meter (credits used/balance/%) to tokens or API-priced dollars for Hy4 Flash alone on a named tier. Sweep Reddit (Arctic Shift mirror), Hacker News, Bluesky, GitHub, V2EX, forums, blogs. Provider coefficients are NOT measurements — never present them as eligible reports.
3. Per-cell verdicts for Hy4 Flash x Lite/Standard/Pro/Max (intl and China separately): N independent eligible reports; values or "not found".
Prior stages (1-3) found: intl tiers $7/$17/$51/$103 for 1000/2600/7900/15900 credits with Hy4 flash listed; list coefficients 10.938/43.906/0.469; promos Nov16-Dec3 50% and Dec4-16 reduced. Verify or refute independently; hunt for what they missed, especially China coefficients and any meter reports.

## Wrapper requirements (orchestrator instructions, binding, NOT part of query)
- Provider-published coefficients/fees are terms, never measurements. Eligible report = dated 2026-11-17..2026-12-17, opened, one model (Hy4 Flash), one named tier, meter tied to tokens/dollars same span.
- Five-hour figures never convert; weekly->monthly x52/12. PAYG Hy4 flash: $0.07/$0.281/$0.003 per 1M (AA/Tencent); China 0.5/2/0.02 CNY.
- Archive every relied page raw into repo stage4/archive/ with MANIFEST.tsv rows (url, fetched_utc, sha256, bytes, file, http_status) — canonical column order. Log unreachable in not-reached.tsv, queries in queries.md.
- Security: no cookies/tokens/logins; no Cloudflare bypass; headless fetches only. Write only under vault + repo stage4 folder.
- Skip browser-fetcher role (no real browser), record that.
- Outputs: run verify + run finish if available; save run-verify.json + run-report.json into repo stage4/; copy final report to repo stage4/final_report.md and run dir (minus huge temp duplicates ok) to repo stage4/run/.
- Repo stage4/README.md: method+volume, tier/steps (skips), reached/not reached, Part A table, Part B table, per-cell verdicts, what stage 4 added, one line: qualifying reports found?

## Modality rationale
Collect: query demands per-tier enumerative terms, typed changes, per-cell verdicts — breadth across named entities with named fields, not a single defended thesis.

## Tier rationale
TBD (Step 1)

## Tier rationale (Step 1)
full: multi-region (intl USD + China CNY), three enumerated asks, adversarial verification of prior-stage claims plus exhaustive venue sweep for rare meter reports — contested/thin evidence needing contradiction, loci, depth, critics. response_format=structured (collect modality: per-tier/per-cell tables, verdicts; 2000-5000 words). citation_style=inline (public deliverable with URL+date per wrapper).
