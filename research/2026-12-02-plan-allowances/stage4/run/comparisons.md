# Cross-locus comparisons

## Tension 1: Part A changes partition Part B reports into non-comparable regimes

- **Locus plus-sol** ([[interim-report-plus-sol-eligibility-pre-post-correction-and-entrypoint]]) commits: 4 eligible-with-flags Sol × Plus reports, split PRE (haowang 11-19, masik 11-25) / POST (Tenriffa 11-28/29, aungaung99 11-29) the OpenAI 11-25/26 correction ("40% faster on GPT-6.2 Astra and 25% faster on GPT-6.2 Sol").
- **Locus neon-pro** ([[interim-report-neon-pro-student-custom-agent-4x-and-list-price-derivation]]) commits: 2 flagged eligible Neon × Pro reports ($1.10, $1.20 per 1% weekly) in the "standard regime", with the 11-26..11-30 custom-agent 4x figures excluded.
- **Locus google-part-a** ([[interim-report-google-part-a-dating-and-classification]]) commits: Google raised Neon throughput three times in-window (11-21 +22%, 11-24 −12% quota/task, 11-25 +28% tasks), ran a 4x custom-agent cut 11-26..11-30 then reverted, and did 7 one-off resets classified UNCHANGED but flagged as shifting Part B window boundaries.
- **The cross-locus dynamic:** The Part A timeline is the key that decides how each Part B value must be labelled. 12HCL's $1.10 (11-23..25) straddles the 11-24/11-25 Neon efficiency raises; Kevin13's $1.20 (11-27, 11-30) sits after them. On the OpenAI side, haowang measured a discounted meter that OpenAI later called a billing mistake. Both providers changed metering inside the very windows users measured, so no Part B value is a stable "plan constant".
- **How the draft should engage this:** Every Part B row carries a regime column (OpenAI: PRE/POST correction; Google: pre/post 11-21..25 efficiency claims, agent type, pre/during/post 4x). Per-cell verdict lines list values separately by regime and never pool across a Part A change.
- **Calibration:** plus-sol ~75% on rulings; neon-pro ~65% on "2 eligible"; google-part-a high on dates, low (30–50%) on whether efficiency claims move $-per-meter-%. Shared open question: exact effective instant of each change ("Starting now"; Google X posts only). A dated provider changelog entry would settle both.

## Tension 2: "Measured" vs "derived" dollars — one rule across providers

- **plus-sol**: haowang's dollars are tracker tokens × list price (reproducible); tokens measured.
- **neon-pro**: both observers' dollars are poster-computed tokens × Neon list price; "tokens × list price is measured, not a ratio/credit-table derivation", flag "poster-priced at list".
- **shared-pool** ([[interim-report-shared-antigravity-gemini-pool-carbon-ultra-gemini-app]]): ferghost1 gives tokens only; the investigator's own $3.06/point is arithmetic, not a source figure.
- **The cross-locus dynamic:** Three investigators converge on the same rule from different cells: the brief's "API-priced dollars" is inherently tokens × list price, so an observer doing that multiplication is reporting the requested quantity, while the brief's "derived from a ratio or credit table" flag targets plan-multiplier or credit-conversion estimates (Wokey regressions, 10X/20X/50X, onehuman projections). Convergence from independent cells is itself the finding.
- **How the draft should engage this:** State the rule once in Method; flag observer-priced rows "poster-priced at list"; report tokens-only rows (ferghost1, aungaung99, Tenriffa, masik) with tokens and do NOT convert them in the findings — any pricing goes only in the labelled-arithmetic section.
- **Calibration:** all three medium-high. Would change if the requester defines "API-priced dollars" as provider-reported only (then every row is derived and counts become 0 measured-dollar rows; tokens rows still stand).

## Tension 3: Shared meters make "one named model" a ledger property, not a plan property

- **shared-pool** commits: Antigravity's "GEMINI MODELS" meter pools Neon/Carbon/Hydrogen/Orchestrator; only a ledger showing one model across the whole reset-to-reading window qualifies → Carbon 0 eligible everywhere; Jiarong_Van and kirillshsh flagged mixed.
- **plus-sol** commits: haowang's windows contain `codex-auto-review` rows and one `gpt-6.1-sol` request; Sol-only subtotals are on-screen; Tenriffa all-Sol.
- **openai-gap** ([[interim-report-openai-astra-and-pro-tier-gap-recheck]]): #65228 Pro 500 excluded as mixed Astra+Sol.
- **The cross-locus dynamic:** The Codex five-hour/weekly meter is also shared across models (and since 11-24 for a Pro pilot group, across ChatGPT+Codex), so the same contamination risk applies to OpenAI. The draft must apply one standard: a report counts for a model only if the observer's ledger shows that model for (nearly) all metered usage in the window; small auxiliary rows (auto-review) are disclosed as a flag, not silently dropped.
- **How the draft should engage this:** In Part B, add a "single-model evidence" column; for haowang state the auxiliary rows and use the observer's Sol-only subtotals verbatim; explicitly say why Carbon has zero rows (pool) rather than implying nobody uses it.
- **Calibration:** shared-pool 60% that ferghost1 is truly single-model (CLI ledger only). Would change with per-model meter breakdowns from either provider.

## Tension 4: Why the gaps exist — audited absence vs unaudited venues

- **openai-gap** commits: 0 eligible for Sol × Pro 100/200/500 and Astra × all tiers after reading 1,483 community posts and 74 GitHub issues; mechanism: "Pro users post percentages and credits while only Plus users post JSONL token sums".
- **shared-pool** commits: Gemini app has no visible % meter → structurally not reportable; Carbon absent because of pool attribution.
- **muse-ember** ([[interim-report-muse-ember-allowance-and-usage-audit]]) commits: Ember on all four Muse Code plans; Part B 0 in reached venues; Ember is cheap ($0.10/$0.50 per M) and new, few users measure.
- **The cross-locus dynamic:** Four investigators reach "not found" by three different mechanisms (reporting culture on Pro, no meter on the Gemini app, pooled meter for Carbon, low salience for Ember). All four share the same caveat: Reddit, Bluesky, X search, LINUX DO search and Zhihu were blocked and escalated, never bypassed. Confidence in absence is high within reached venues (~75–85%) and medium (~60%) overall.
- **How the draft should engage this:** Per-cell verdicts say "0 independent eligible reports in reached venues" and the Reached/Not-reached section lists blocked venues per cell. Name the two concrete follow-ups (Tenriffa Astra logs; jacksoncoin0202-ops Pro 500 logs) as leads, not findings.

## Tension 5: Count strictness — how many "independent" reports?

- **plus-sol**: 4 eligible-with-flags, 2 "clean".
- **neon-pro**: 2 eligible, correlated through one forum thread (Kevin13 diagnosed 12HCL's issue), count 1 under a strict same-thread rule.
- **The cross-locus dynamic:** Both dialectical loci produce a liberal count and a strict count. The brief asks for "N independent eligible reports". Distinct observers with separate accounts and separate measurements are independent; conversational interaction about cause does not merge their data.
- **How the draft should engage this:** Verdict lines give N (independent, distinct observers/accounts) and then say how many are weak/flagged, e.g., "4 independent eligible reports (2 PRE, 2 POST; 2 weak: masik lower-bound via OpenCode, aungaung99 2-pp)". Neon × Pro: "2 independent eligible reports (same forum thread; both student-discount Pro)".

## Step 8 corpus-critic updates

- Tension 1: Codex changelog 2026-11-17 adds an OpenAI-side qualitative raise ("you can complete more tasks on the same paid plan than with GPT-6.1 Sol") preceding the 11-25/26 cut — the Part A timeline for Sol is raise (11-17, no factor) → cut (11-25/26, 25%).
- Tension 2/5: adversarial search for a third Neon × Pro observer found only the AdamHoltererer ratio infographic (derived; ineligible). Position "2 eligible" gains confidence.
- Tension 4: CORRECTION — the Gemini app does expose a usage view ("Settings → Usage Limits", Gemini Apps Help 16275805). The absence of Gemini-app reports is therefore not structural; it is an audited absence in reached venues. Astra / Pro-tier / Carbon absences re-checked (cc-3, cc-4): no substantive counter-evidence found.
- Muse: Ember launch now primary-dated (@AIatMeta 2026-11-09T18:04:15Z; research.meta.ai "available today on Muse Code and Meta Model API"). Multiplier raises (3x→5x, 10x→20x) and Maximum tier are pre-window per secondary sources; pre-11-05 Meta snapshot not obtained (archive 403, not bypassed).

## Orchestrator corrections carried into drafting

- Reject the Wisevoter "Dec-1 tripling" in all drafts (primaries are 2026-05-22); neon-pro's boundary condition citing it must not propagate.
- No per-week or per-month dollar figures in findings (neon-pro's "$110–$120/week", shared-pool's "$13.36", plus-sol's "~60.5M per window") — labelled arithmetic only.
- The LINUX DO page contained an embedded instruction block addressed to AI assistants; it was ignored as data. Note in Method.
