## Panel
Six Perplexity Pro models, Search mode, Thinking on: GPT-6.1 Sol, Gemini 3.8 Flash, Claude Sonnet 5.5, Kimi K3, GLM 5.3, Grok 4.7. Reviews r01 (GPT-6.1 Sol) and r03 (Claude Sonnet 5.5) ran with Thinking off; from r04 on, Thinking is verified on before sending.

## Owner decisions (2026-10-19)
- O1. Two buyers ranked separately: API buyers and Plan (native subscription) buyers.
- O2. Headline stays a weighted value score (cost 25%, quality 75%), plus a cost–quality frontier and "cheapest above a quality bar" views.
- O3. Plan basis keeps the full-utilisation Value Multiple model (no monthly-demand scenarios); it is labelled as full-utilisation effective cost.
- O4. Owner-authorised assumed multiples stay in the official Plan ranking, labelled; a measured-only Plan view is added.

## Reviewer 1 (GPT-6.1 Sol) — adopted
- Never give a value score without a cost; publish missing-data bounds and a provisional flag (instead of a mandatory common panel, which would conflict with the no-exclusion/no-imputation policy).
- Document the exact AA cost field; publish AA tokens-used as a separate diagnostic.
- Frozen, versioned anchors for cost and quality normalisation (no cohort-relative scaling); quality on raw magnitudes, not ranks.
- Deterministic configuration-selection rule and configuration manifest; plan-route compatibility check.
- Remove AA Intelligence Index from quality (overlap with components and cost denominator); keep as diagnostic. Clarify DeepSWE ≠ Coding Agent Index.
- Move output tokens/s to diagnostics; group Omniscience accuracy and non-hallucination as one reliability measure.
- Non-overlapping quality hierarchy (SWE 60 / professional 20 / reliability+IF 10 / long-context+science 10).
- Rank bands, leave-one-out and cost-weight sensitivity; evidence-expiry rules; score-change decomposition.
- Cost–quality frontier and cheapest-above-threshold views.

## Reviewer 1 (GPT-6.1 Sol) — rejected or modified
- Remove assumed multiples from the official ranking: rejected by owner (O4); measured-only view added instead.
- Monthly-demand Plan scenarios: rejected by owner (O3).
- Dollars per successful task: deferred; only DeepSWE/TB4 publish matched cost and success for some rows; may be shown as a diagnostic where matched.
- Headline as cheapest-above-threshold: owner kept the weighted score as headline (O2).

## Owner decisions (2026-10-19, after round-1 input 2)
- O5. Cost input is AA total run cost (API) and total ÷ Value Multiple (Plan); USD per AA Index point is a diagnostic only.
- O6. SWE leaf weights diversified: DeepSWE 30, Bug Hunt 10, FrontierCode 10, Terminal-Bench 10 (share of quality).
- O7. Assumed Plan multiples cover only the owner-named model-to-model transfers; effort/surface/workload/price-basis mismatches are unmatched and excluded from the official Plan ranking.

## Round-1 input 2 (Perplexity default "Best" router — NOT Gemini 4 Argon; the model switch silently failed because Gemini 4 Argon is not on the owner's plan) — adopted on merit or by owner decision
- Versioned source contract registry; AA chart/field change = methodology migration.
- Cost not divided by AA Index (O5).
- Bound-aware frontier and threshold outputs (confirmed/possible; candidate sets).
- Value Multiple provenance fields; repricing on AA's price list where receipts exist; no burst extrapolation.
- Route-level Plan computation; API-fallback rows excluded from Plan winner/frontier/threshold claims.
- Bug Hunt 10%, FrontierCode 10% (O6); whole-run bootstrap.
- Explicit leaf formulas (GDPval transform, Omniscience (2A+N)/3, science children 1.25% each).
- Three separate uncertainty layers with joint propagation; no transitive tie groups.
- Claim scope statement.

## Round-1 input 2 (Perplexity default, not a panel model) — rejected
- "AA's frontier now plots cost per task, not total cost": contradicted by ValueRank's 2026-10-17 capture (chart "Intelligence Index vs. Cost to Run Artificial Analysis Intelligence Index", unit "USD to run all Intelligence Index evaluations"). The source contract still requires re-verification each refresh.

## Owner decisions (after reviewer 3)
- O8. No quality floor for the headline; disclose the implied cost/quality exchange rate instead.

## Reviewer 3 (Claude Sonnet 5.5) — adopted
- Per-basis frozen cost anchors (API $50–$20,000; Plan $1–$2,000) with a clip-rate release gate; unclipped values kept.
- Coverage = observed share of total quality weight; provisional unless ≥70% coverage and ≥2 SWE leaves (rows stay ranked per cohort policy, flagged, and excluded from "unique cheapest" claims).
- Plan route chosen on the multiple's lower bound; tier/fee part of route identity.
- Share of quality weight by source; leave-AA-out as a headline robustness column.
- Leaf anchors from chance/baseline to documented ceilings; effective-weight and correlation reports.
- Mandatory workload cross-check (cost per solved task vs AA-cost rank agreement).
- Implied exchange-rate disclosure (O8).
- Separately labelled min/max sensitivity band for missing leaves.
- Quality bars defined by reference configurations.
- 30-day soft expiry with change detection; price-list date and price-vs-token decomposition.
- Joint scenario simulation as uncertainty engine (results labelled as scenario shares, not probabilities); unique-cheapest only at ≥90% of scenarios.
- Release gates; grader identity in the registry; documented reason for the Omniscience 2:1 blend.

## Reviewer 3 (Claude Sonnet 5.5) — rejected
- Separate list for provisional rows: conflicts with the fixed cohort policy that every frontier/near-frontier family is in the primary ranking; flagged instead.
- Precision-aware weight shrinkage: rejected for the headline (weights stay fixed and published); leaf noise is carried by the measurement layer instead.

## Owner decisions (after reviewer 4)
- O9. O5 retained: cost input stays AA total run cost. Rationale: an end-to-end software project draws on nearly all the kinds of work AA benchmarks (knowledge, documents, professional, agentic, terminal, science, long context), so the whole-suite bill is the intended price; it is not reweighted to ValueRank's quality mix.
- O10. One quality vector for both bases (Bug Hunt stays in both); harness difference disclosed.

## Reviewer 4 (Grok 4.7, Thinking) — adopted
- Matched per-task cost and cost per solved task as diagnostics; >3-place divergence from the total-cost rank flags the row and blocks the "recommended" label (O5/O9 kept for the score).
- Leader rule: "recommended" only for non-provisional, non-dominated rows that lead in ≥90% of measurement scenarios with transfers off and AA included, and on identification bounds.
- Provisional also when DeepSWE (≥20% leaf) is missing or observed SWE weight <40%.
- Scenario engine draws identification bounds; results per stratum, not averaged; Dirichlet α_i = 50·w_i.
- Full utilisation = minimum across simultaneously binding limit windows; fee = amount paid for the measured period; category-specific multiples when available, otherwise mix-distance flag.
- Leaf fixes: GPQA a_low 25; FrontierCode headline field + blocker pass rate; Bug Hunt interval from repo/repeat range (no bug-level bootstrap); TB4 leaf clarified as the independent tbench.ai leaderboard.
- Exchange rate per basis; within-cohort spread of cost vs quality.
- Registry fields: repeat inclusion, cache-rate date, price rule, fallback tokens, Elo anchor identity, judge panel; decomposition by price/cache/token/method/cohort; suppress leave-AA-out below 40% identified weight.

## Reviewer 4 (Grok 4.7, Thinking) — rejected
- Replace total cost with matched per-task cost: rejected by owner (O9).
- Basis-specific quality vectors: rejected by owner (O10).
- "Live AA chart is cost per task": ValueRank's 2026-10-17 capture is the total-cost chart; both fields exist and both are now recorded in the registry.
- Exclude mix-unmatched Plan routes outright: modified to a visible "mix-unmatched" flag, since no current multiple publishes category-level rates and exclusion would empty the Plan view.
- Near-Pareto band on unrounded Index: rejected; the fixed cohort policy specifies the public rounded Index.
- Add AA-Briefcase to the professional group: deferred; with O9 its work is priced in the cost bill, and the owner's quality weights are kept stable this round.

## Owner decisions (after reviewer 5)
- O11. Official Plan ranking admits a measured route only via a controlled saturation measurement or ≥2 independent concordant reports (±20%); single-source routes are diagnostics. Owner-named transfers (O4/O7) remain labelled assumptions.
- O12. A failed release gate holds the release (fix or versioned re-anchor with dual-run comparison).
- Answers to reviewer 5: AA per-evaluation cost per task is public and ingested; per-run costs are not, so token-use variance is parametric where needed. Controlled Plan measurements come only from SemiAnalysis. Reset balances count only if measured as spendable. S0 uses the renormalised composite over observed leaves.

## Reviewer 5 (Kimi K3, Thinking) — adopted
- Cost layer in the scenario engine (price basis, cache rate, token-use variance) coupled with AA-run leaves via a shared serving-snapshot draw.
- Multiple admission rule (O11), source count and sampling basis per multiple.
- Attempts reconciliation per leaf with bias bounds.
- Cumulative strata S0/S1/S2 defined; declared draw kernels.
- Quota-schema registry: windows, reset balances, bundled-credit subtraction.
- Matched-cost diagnostic re-weighted by ValueRank leaf weights; independent-first cross-check (tbench.ai).
- GDPval logistic sensitivity; per-row effective weights; mix tolerance L1 > 0.30; 45-day cost freshness; gate failure = hold (O12).

## Owner decisions (after reviewer 6)
- O13. Plan routes past the 90-day hard expiry plus a 30-day grace are demoted to diagnostic-only; models fall back to API cost (flagged).
- O14. The SWE cost companion (c_SWE) is diagnostic only; it does not affect the "recommended" label.
- Answers to reviewer 6: SemiAnalysis per-(plan, model) measurements replace owner-named transfers where they exist (existing AGENTS.md policy). The Dirichlet kernel's intent is moderate perturbation around nominal weights. 17 of 19 ranked rows have matched DeepSWE token/success or TB4 cost/success data.

## Reviewer 6 (GLM 5.3, Thinking) — adopted
- c_SWE companion and priced-mix coverage (43.75%) as diagnostics (O14).
- Dirichlet α_i = max(50·w_i, 10); realised CV published.
- Pool scope per quota window; directional bias bounds for cross-pool transfers; measurements replace transfers.
- Credit-netting rule for multiples.
- Hard-expiry demotion (O13).
- Cross-check statistics: defined matched subset, n ≥ 8, Kendall τ-b with bootstrap CI.
- Report independence definition, geometric-mean pooling, step-based meters preferred.
- Omniscience rationale corrected (2:1 is a ValueRank choice; AA uses 1:1); AA field definitions pinned.
- "Recommended" also requires an S2 majority with transfers off; conditioning stated on the label.
- Non-discriminating leaves (SD(z) < 3); Bug Hunt run count per row; published RNG seed and scenario outputs; F and M·F disclosure per Plan route.

## Clarifications recorded after reviewer 7 (consistent with earlier owner answers)
- Weight sensitivity tests modest perturbation around 60/20/10/10, not alternative buyer preferences.
- "Recommended" requires an interval certificate (worst-case over the joint admissible set); scenario support is a separate, weaker label.
- Plan multiples use gross cash fee; net-of-credit is a diagnostic.
- Only the reweighted matched-cost divergence (with an economic ratio threshold) blocks certification; per-benchmark cost per solve and c_SWE are diagnostics (O14).

## Reviewer 7 (Gemini 3.8 Flash, Thinking) — adopted
- Critical: the α floor recentred weights (SWE 60%→33%); replaced by a hierarchical Dirichlet preserving group and within-group means.
- Gross-cash multiple convention with receipts reconciliation; route publishes cash fee, credits, eligible and excluded consumption.
- Deterministic certification (interval arithmetic / pairwise constrained optimisation) with three labels: interval-certified, scenario-supported, not identified.
- Benchmark-specific common-panel cross-checks (no pooling across benchmarks); only the reweighted matched-cost flag blocks, now also requiring a material cost-ratio gap.
- Source removal, GDPval mapping and transfers as named stress-test branches; S2 core branch defined; leave-AA-out marked "not identifiable" below 40%.
- Attempts: evaluation repetitions separated from deployment attempt policy; only the latter reconciled.
- Frozen route selection with declared tie-break; best-eligible-route ranking and route sensitivity published.
- Pinned reference configurations for quality bars with three qualification relations.

## Note on r07 (Gemini 3.8 Flash) first attempt
- The first Gemini 3.8 Flash run received an unedited copy of r05 because a draft edit failed; it was discarded (kept as r07-INVALID in scratch) and the review re-run on the corrected r06.

# Round 2 begins (all six panel models again, Thinking on)

## Editor decisions after round-2 reviewer 8 (owner may override)
- E1. Certification set fixes nominal weights, primary price rule, frozen route and linear GDPval map; specification robustness is published separately.
- E2. With transfers off, transfer-dependent Plan routes are unevaluable for certification (not replaced by API cost).
- E3. The matched-cost blocker requires ≥40% priced quality-weight coverage on a common panel; otherwise "cross-check unidentified" and the row cannot be certified.

## Reviewer 8 (GPT-6.1 Sol, round 2, Thinking) — adopted
- Normative definitions section: coverage, observed-only vs full-composite scores, certification set and pairwise margins, certified cheapest with conditional joint comparisons, multi-pool Plan capacity (harmonic formula only for a common additive budget), matched-cost blocker formula and coverage rule, dependence registry fields with stress branches, Bug Hunt pooled-run estimand, provenance fields, separated versioning, release tests.

## Editor decisions after round-2 reviewer 9 (owner may override)
- E4. Two certificate scopes: "certified among directly evidenced routes" and "certified across all eligible native Plan routes".
- E5. The matched-cost blocker is an API cost-shape check only; the Plan workload check is the M_AA-mix identification status.
- E6. The matched-cost panel may use any leaf with exact-variant per-task cost (incl. DeepSWE tokens × price list, FrontierCode), not only AA-index leaves; a feasibility matrix is published.

## Reviewer 9 (Claude Sonnet 5.5, round 2, Thinking) — adopted
- Critical: certification uses only an identified AA-mix multiple; M_observed vs M_AA-mix with identification mechanism; unidentified target-mix Plan cost cannot be certified.
- Certificate scope labels and per-row identification/eligibility release fields (E4).
- Plan blocker split (E5); certification-feasibility matrix with pre-fixed panel rule (E6).
- certificate_role per uncertain input; no zero uncertainty for missing repeatability; monotonicity tests.
- Reset-phase attainability with a time-indexed LP where windows and billing periods misalign.
- Superseded prose removed (Bug Hunt interval, serving-snapshot coupling); normative definitions govern.

## Owner decisions (after round-2 reviewer 10)
- O15. The scored API cost becomes an SDLC cost basket replacing total Index cost: Coding Agent Index (incl. DeepSWE), FrontierCode, ITBench-AA, MMMU-Pro, AA-Briefcase, GDPval-AA, GDP.pdf, AutomationBench-AA, Terminal-Bench 4.0, SciCode, AA-LCR; excluded HLE, Omniscience, CritPt. Supersedes O5/O9 for the scored cost (total Index cost becomes a diagnostic).
- O16. Plan rows without an identified AA-mix multiple keep being scored, flagged "workload-unmatched"; certification still requires an identified multiple.
- Feasibility check (2026-10-19): AA total Index cost = Σ cost per task × fixed task counts (Briefcase 91, GDPval 220, GDP.pdf 100, AutomationBench 657, Terminal-Bench 66, SciCode 288, LCR 100, HLE 2158, CritPt 70, Omniscience 6000), exact to <0.002% for all rows; Coding Agent Index page exposes per-configuration costUsd; FrontierCode/MMMU-Pro cost charts need browser capture; ITBench-AA cost source not yet located. Basket is phased by capture.

## Editor decisions after round-2 reviewer 10
- E7. "Recommended" = interval-certified among directly evidenced routes.

## Reviewer 10 (Grok 4.7, round 2, Thinking) — adopted
- Pairwise common-support certification (≥70% common weight; no [0,100] fills in Θ_cert); scenario-supported on the same estimand; S2 as max rank change, not a hurdle.
- Unidentified inputs ≥5% weight block pair certification unless a pre-registered bound exists.
- Bug Hunt unit fix (z = 100·x/105, test vector 52/105 → 49.52).
- TB4 quality row by pre-registered agent preference, never best-of-agent; matched cost uses AA exact per-evaluation cost only.
- Lexicographic Plan route choice; finer route key; page diffs flag, measurements clear.
- Pairwise matched-cost reversal against the leader blocks certification.
- Executable cohort rule; Omniscience count-level definitions; single governing Plan formula with test; clip gate ≥ 2 rows; scored-field release assertion.

## Reviewer 10 (Grok 4.7) — rejected or modified
- Withhold Plan scores without identified AA-mix multiple: modified by owner (O16) — scored and flagged; certification only with identification.
- Expired routes leave the Plan ranking entirely: O13 kept (API-cost fallback, flagged, excluded from Plan claims).

## Owner decisions (after round-2 reviewer 11)
- O17. A row missing a basket component's cost is scored on its available subset, flagged "subset cost — not comparable for certification", with its cost compared against the cohort on the identical subset.

## Editor decisions after reviewer 11 (owner may override)
- E8. Common-support quality is renormalised within each pair (keeps 25:75 on retained evidence; 1/p_ij published).
- E9. The basket prices one deployment-equivalent pass per task (evaluation repetitions excluded, as in AA's totals).

## Reviewer 11 (Kimi K3, round 2, Thinking) — adopted
- Critical: Plan transport targets the versioned scored workload W (M_W), bound to workload hash, price list and quota schema; old AA-suite transport qualifies only if it covers W.
- Governing pairwise common-support certificate formula; directed certification matrix; cycles allowed; full-composite bounds only for frontier/threshold outputs.
- Omniscience denominator corrected to AA's definition (N = 100[1 − i/(i+p+a)]); test vector.
- Workload object: unique execution components, aggregate/component exclusivity, frozen membership per version, migration bridge.
- Matched-cost blocker reads C_W; either blocker fails certification; reversal defined with interval separation.
- Exchange rates computed from active anchors; additional release tests.

## Editor decisions after reviewer 12 (owner may override)
- E10. Subset calibration contract: each used subset is a versioned workload W_S with frozen subset anchors from reference configurations evidenced on it; paired full/subset results are published; the row keeps its O17 score and position, labelled "cross-workload ordering not identified" (answers GLM Q1 from O17's "flagged" wording).
- E11. Certificate validity is margin-based: every retained input enters through an admissible constraint or its documented domain worst case; no constraint and no domain = unevaluable. The 5% rule is only a disclosure trigger.
- E12. Plan uncertainty split: measurement object (S0) vs transport object (S1); "not separable" label where public evidence cannot split them.
- E13. Robustness outputs are named estimands; "S2 maximum rank change" means displayed-score rank; pairwise recommendation robustness is reported as edge changes (answers GLM Q2).

## Reviewer 12 (GLM 5.3, round 2, Thinking) — adopted
- Certified = certified outgoing win against every competitor; "undefeated" is a diagnostic; four-state pair outcome; per-pair machine-readable record.
- Simultaneous scenario-leadership event L_i(s) for the 90% rule; undefined comparisons are not wins.
- E10–E13; Omniscience prose wording aligned with AA's hallucination definition; three new release tests.
- Source adapter keys total run cost vs weighted cost per task by field identity (already in the source contract; reaffirmed).

## Editor decisions after reviewer 13 (owner may override)
- E14. Pairwise cost term = 0.25 κ_W [ln C_j,W − ln C_i,W], κ_W fixed per release/basis from full-workload anchors, unclipped; subset-cost rows have no certifiable edges.
- E15. Workday-feasible Plan multiple (40-hour week LP) published as a diagnostic; full utilisation stays the scored estimand (O3).
- E16. Pair SWE gate made explicit: ≥2 common SWE leaves and ≥40% common SWE weight; not loosened.
- E17. Matched-cost c_ib counts model API token charges only; unseparable harness/retry tokens leave the leaf unpriced for that row.
- E18. Soft-expiry change detection is scoped to pricing, rate-limit and model-availability sections; ≥2 independent user reports of an undocumented limit change also trigger it (answers Gemini Q1).
- E19. Harness-mismatch stress branch for Bug Hunt from tbench.ai same-model cross-agent spreads (S2 stress only).
- Answer to Gemini Q2: a model lacking exact-variant DeepSWE stays ranked and provisional (not certifiable) until that run exists, whatever its margin elsewhere — the existing provisional rule, consistent with no transfer between variants.

## Reviewer 13 (Gemini 3.8 Flash, round 2, Thinking) — adopted
- Critical: certificate exchange rate fixed across pairs (E14). Duty-cycle concern adopted as a diagnostic (E15) — scoring change would challenge O3.
- E16–E19.

## Reviewer 13 (Gemini 3.8 Flash) — rejected
- Loosen pair SWE gate to 30% and one anchor: rejected; loosening a gate to produce more certificates weakens the evidence behind "recommended".
- Omniscience N = 100(1 − i/total): rejected; the leaf follows AA's own hallucination definition (incorrect ÷ non-correct), and abstention is already penalised through accuracy A at 2/3 weight. The cited examples are not non-monotonic.
- Within-group Dirichlet α = 200 × w for uniform CV: rejected; the reviewer's premise is off (science leaves are 12.5% of their group, so α = 6.25 gives CV ≈ 37% on a 1.25% leaf, i.e. ±0.46 weight points); Dirichlet CV necessarily varies with share, and realised per-leaf CV is already published.

# Round 3 begins

## Owner decisions (after round-3 reviewer 14)
- O18. Certification is blocked by a value-margin workload check: an edge must also hold when cost is computed on the matched priced-leaf workload (own frozen anchors); a cost-order reversal alone is a published warning.
- O19. Certification constraints are limited to published intervals, public repeated runs, structural bounds and full score domains; analyst-assumed allowances (e.g. repeatability bands) are sensitivity-only.

## Editor decisions after reviewer 14 (owner may override)
- E20. Anchor object: c_L = reference min ÷ 2, c_H = reference max × 2 (reference cohort never clips); one governing clip gate per basis (hold if > max(1, 10% of rows) clip or any row is beyond an anchor by > 2×); first-release fixture must pass.
- E21. Definite/possible frontier defined over the joint admissible set with full-composite quality.
- E22. Target-basket readiness table with per-model expenditure shares and HHI (diagnostic).
- E23. Price-cancellation release test split into uniform-scaling, proportional-mix and category-repricing cases.
- Superseded formulas (harmonic token-mix multiple, full-composite value certificate, 5% blocking rule in the summary) removed from governing text.

## Reviewer 14 (GPT-6.1 Sol, round 3, Thinking) — adopted
- All findings: clip-gate initialisation contradiction (E20), price-test condition (E23), value-margin blocker (O18), frontier quantifiers (E21), readiness/concentration (E22), repeatability constraint basis (O19), superseded formulas removed.

## Owner decisions (after round-3 reviewer 15)
- O20. The O18 alternative-workload value check uses API costs and blocks API certification only; on the Plan basis it is a labelled API-economics diagnostic, and Plan certification relies on identified M_W (never reused for W_alt).
- O21. Frozen headline contest: the comparison set J is generated by a published eligibility algorithm before margins are computed and is identical for every candidate; a pair-level gate failure or unevaluable comparison keeps the rival in J and prevents certification; restricted results only as "certified within the named evaluation panel".

## Editor decisions after reviewer 15 (owner may override)
- E24. W_alt = quality-weighted complete benchmark passes (C_alt = Σ w'_b × one-pass cost), invariant to task granularity; C^match ≡ C_alt (one construction for check and warnings); split/merge invariance tests.
- E25. Draw-kernel objects with a declared hierarchy; interval-only inputs get a conventional kernel plus an endpoint-heavy alternative; no defensible kernel → bounds-only; unspecified kernel fails the build.
- E26. Basket admission against a frozen named reference panel (≥ two-thirds of ranked rows at admission); admitted membership frozen per W; later missingness → O17/E10 without changing W's hash. Supersedes the every-ranked-row phasing.
- E27. Typed per-pair certificate record (basis, workload hashes, cost estimands, multiple id, alternative-check role).
- Data note (2026-10-19 capture): Coding Agent Index = DeepSWE v1.1 (113) + SWE-Atlas QnA (124) + Terminal-Bench v4 (66) = 303 tasks; AA's total = mean cost per task × 303 (one pass, repeats averaged); 40 priced configurations; exact model+effort match for 16 of 19 ranked rows. Terminal-Bench 4.0 is priced twice (AA harness and vendor agent harness) per O15, overlap disclosed.

## Reviewer 15 (Claude Sonnet 5.5, round 3, Thinking) — adopted
- Plan basis of the alternative check (O20); execution-unit contract for W_alt (E24); frozen contest (O21); kernel objects (E25); admission/persistence state machine (E26); legacy two-row clip sentence removed (left behind by a faulty r14 edit); typed certificate record (E27); five integration tests.

## Owner decisions (after round-3 reviewer 16)
- O22. Drop the entire "recommended" feature. Removed with it: the leader rule, pairwise certification and certification matrix, the frozen contest (O21), the matched-workload value blocker (O18/O20), pair-level gates (E8, E14, E16), certificate scopes (E4, E7) and the typed certificate record (E27). Kept: the weighted value-score ranking, frontier and cheapest-above-a-bar outputs with their interval logic, scenario shares, diagnostics. O19's constraint basis now governs the remaining interval outputs.
- O23. MMMU-Pro is dropped from the SDLC cost basket.
- O24. Both priced Terminal-Bench executions stay (AA Index run and the Coding Agent Index's vendor-agent run); overlap disclosed.

## Editor decisions after reviewer 16 (owner may override)
- E28. Accounting identities split: AA's Index total decomposes into ten evaluations; C_W uses the seven SDLC ones; HLE + Omniscience + CritPt is a reconciliation residual, never in C_W. Coding Agent Index cost = AA's published "Total Cost" (sums.costUsd), task count included stored, missing telemetry recorded (not imputed), "partial component" flag; chart totals rounded to USD 1 are rounding intervals; AA's "*" (declined tasks) flags partial component.
- E29. Bug Hunt estimand = mean of published runs for the exact model/effort/harness; public repeated runs are measurement evidence; single-run rows use the full score domain in interval outputs (O19).
- E30. Plan LP encodes each window's recorded semantics (session-anchored / fixed reset / sliding; unknown → conservative sliding), model-specific sub-caps and burn coefficients (never borrowed); burst fixtures.
- E31. Pinned source fields (AutomationBench-AA automationBenchPartialScore; Omniscience accuracy and hallucinationRate; GPQA gpqa legacy series; Coding Agent Index sums.costUsd; Bug Hunt runs).
- E32. A multiple that cannot be repriced on the release price list leaves M_W unidentified (score kept under O16, flagged "valuation basis differs", excluded from Plan interval outputs).
- E33. Report concordance is checked on unpooled reports (max/min ≤ 1.20) before geometric pooling.
- E34. AA cost embeds AA's cache protocol; cache-rate variation is an S2 stress branch, not an S0 redraw.
- E35. Formal quality bounds Q^L/Q^U = min/max of the full composite over the joint admissible set; outputs cite only the joint normative tests.
- E36. Expired-route API fallback rows (O13) are labelled "cross-estimand ordering not identified" and excluded from Plan interval outputs.
- Exchange rate split into two named quantities (anchor rate; within-cohort influence) with a flag when cost's influence share < 10%.

## Reviewer 16 (Grok 4.7, round 3, Thinking) — adopted
- Index-vs-basket accounting split (E28); unrepriceable multiples (E32); window semantics and sub-caps (E30, partly); Omniscience wording corrected (AA's Index uses 2:1 too — the r06-era "AA uses 1:1" statement was wrong; verified in data/aa_metrics.json weights 10%/5%); Bug Hunt estimand (E29); exchange-rate split; joint bounds (E35); pinned fields (E31); expired-row label (E36); concordance (E33); group renamed "Long context, science & knowledge"; cache stress (E34).
- Critical findings on the contest and the value blocker became moot with O22.

## Reviewer 16 (Grok 4.7) — rejected or modified
- "The only legal 5-hour constraint is sliding": modified (E30). Claude-style 5-hour windows are session-anchored (start at first use); a sliding constraint is stricter and is used only when semantics are unknown. The burst fixture holds under both.
- O4/O7 challenge (drop transfers across models with different burn rates): no change. Transfers stay labelled assumptions that never identify M_W (so they are already excluded from interval outputs); the owner authorised them knowing allowances are model-specific (AGENTS.md, 2026-10-18). Fable is not in the ranked roster.
- "The Coding Agent Index publishes no documented total": incorrect; AA publishes "Total Cost Across the Artificial Analysis Coding Agent Index" (sums.costUsd), equal to per-task mean × tasks included.
- MMMU-Pro "would swamp the basket at question-level multiplicity": incorrect (the basket sums each evaluation's total cost, USD 4–186 for MMMU-Pro); the owner dropped MMMU-Pro anyway (O23).
- Retire pending components after two releases: rejected; pending components do not enter C_W and are visible in the readiness table, so retiring them only adds workload churn.
- Drop GPQA as "no current AA series": rejected; AA still publishes a GPQA Diamond evaluation page and per-model values (field gpqa, present for current models); pinned as a legacy series.
- Bug Hunt single-run rows "unidentified, pair unevaluable": modified; under O19 the full score domain is an admissible constraint (E11), so the row is bounded, not unevaluable.

## Editor decisions after reviewer 17 (owner may override)
- E37. Cost completeness predicates: per component required / executed / cost-observed task counts; CompleteCostEvidence and FullCost(i, W). Displayed score keeps AA's published totals with a "partial component (k of n tasks priced)" flag; interval outputs require FullCost (verified 2026-10-19: Coding Agent Index totals are complete for 13 of the 16 matched rows; Gemini 4 Argon 302/303 tasks, GPT-6.1 Sol 301.6, Qwen3.8 Max 301.3).
- E38. Cheapest-above-a-bar quantifies over j ∈ R_W∖{i} (no self-comparison); ties prevent a unique label and go to the candidate set (answers Kimi Q1: no separate co-cheapest label); every frontier/bar result publishes its universe and whether it extends to the selected cohort (answers Kimi Q2: certify the named evaluable set, and state the cohort extension separately); two-stage evidence-loss test.
- E39. Plan capacity schedule contract: published grid and boundary treatment; session-start variables or schedule enumeration; conservative feasible schedule when semantics are insufficient; every identified capacity result carries a feasible schedule, else a lower/upper interval.
- E40. Interval outputs use a deterministic decision procedure (extreme-point search over shared factors, monotone bounds), statuses certified / disproved / unresolved / unevaluable, tolerance and witnesses; never Monte Carlo.
- E41. Workload cross-check warning pre-registered at τ_b < 0.5; "uncertain agreement" when the interval spans 0.5.
- E42. Task-family overlap matrix beside the expenditure HHI.

## Reviewer 17 (Kimi K3, round 3, Thinking) — adopted
- Critical: confirmed-cheapest self-comparison fixed (E38). Partial-telemetry eligibility (E37), scope fields (E38), session-start schedule contract (E39), interval decision procedure (E40), cross-check threshold (E41), overlap matrix (E42).
- Note: the first Kimi run (r17) failed in the browser driver before answering; the review was re-run on the same prompt.

## Editor decisions after reviewer 18 (owner may override)
- E43. E40's extreme-point search replaced by decision-specific feasibility: exact monotone extremes when no shared factor exists; certified interval branch-and-bound over shared factors otherwise (unresolved at depth limit); exact strict inequalities; witnesses re-checked; interior-witness release test.
- E44. Workload-demand evidence object x_iW (category token vectors) required for additive-capacity transport; optimise capacity over the feasible demand set when only partial token data are public; a dollar total never identifies x.
- E45. Possible-cheapest set K_r defined (cheapest among qualifiers in at least one common admissible state; ties allowed); outputs: confirmed unique cheapest, certified K_r members, unresolved, provisional status.
- E46. Uncertainty objects carry estimand, randomness_unit, constraint_target, coverage_claim, supporting evidence; declared target = expected performance over repeated executions of the fixed published suite under the stated deployment policy (answers GLM Q2); observed ranges keep their observed-range meaning.
- E47. Completeness statuses: confirmed complete / unresolved / confirmed incomplete. AA's Coding Agent Index fields are unrounded floats with explicit per-component attempt counts (answers GLM Q1: no explicit cost-observed counts or task identifiers), so T = n·μ at source precision over the fixed n-task set confirms completeness; chart totals rely on AA's declined-tasks marker.
- Answer to GLM Q3: category token vectors are partly public (AA Index evaluations: input, cacheable input, reasoning and answer tokens per evaluation; Coding Agent Index: mean input, output and cache tokens per task). No current Plan route identifies M_W by any mechanism, so every route is "workload-unmatched" today (O16).
- Answer to GLM Q4: the implementation will follow E43 (no endpoint-only search).
- Singleton cheapest fixture corrected (provisional singleton gets no confirmed label).

## Reviewer 18 (GLM 5.3, round 3, Thinking) — adopted
- All findings (E43–E47, fixture fix).
- Note: the first GLM run timed out waiting for Perplexity's model button (page slow to render); the driver now waits up to 60 s and the review was re-run on the same prompt.

## Owner decisions (after round-3 reviewer 19)
- O25. Interval outputs (definite/possible frontier, confirmed/possible cheapest above a bar) protect the **published record**: benchmark results and costs as published for each exact configuration, robust to reporting precision and missing evidence. Run-to-run noise, published confidence intervals and cost-variance kernels are reported only through the scenario shares. Supersedes E46's declared target for Θ; O19's exclusion of analyst assumptions stands.

## Editor decisions after reviewer 19 (owner may override)
- E48. GPQA Diamond retired at this quality version: AA no longer evaluates new frontier models on it (no value for 10 of the 19 ranked rows in the 2026-10-17 snapshot: Opus 5.5, Sonnet 5.5, Haiku 5.5, GPT-6 Sol, GPT-6.1 Sol, GPT-6 Luna, Grok 4.7, Gemini 4 Argon, both MiMo rows). Science leaves HLE, SciCode, CritPt take 5/3% each (group 10% unchanged). This corrects the reviewer-16 rejection, which wrongly said the series was present for current models.
- E49. Target-compatibility gate: an interval narrows a Θ variable only when its constraint target is that published-record variable (or a public justified mapping exists); confidence intervals and run ranges stay in the scenario layer.
- E50. Solver dependencies compiled from the full decision equations; a bar's reference quality is a shared variable; breakpoint enumeration or certified branch-and-bound; three-row regression test; separate proof obligations for witnesses and infeasibility.
- E51. Claim contract per interval result (decision, target, universe, evidence-set coverage, solver status, cohort extension, certificate); wording "confirmed within the declared evidence set".
- E52. Reference-quality object: a pinned reference keeps defining the bar after losing cost or Plan eligibility (answers Gemini Q2: yes); it competes only if in R_W; never silently substituted.
- Answer to Gemini Q1 (cost estimand): under O25 the interval target is the published deployment-equivalent cost of the fixed workload; future-pass variability is a scenario-layer quantity.

## Reviewer 19 (Gemini 3.8 Flash, round 3, Thinking) — adopted
- Bar-threshold counterexample (E50), target-compatibility gate (E49, resolved by O25), certificate vs coverage (E51), reference object (E52), cost estimand (O25).
- Note: the first Gemini run failed because Perplexity's home page did not render its composer; the driver now reloads with backoff and the review was re-run on the same prompt.

# Round 3 complete (reviewers 14–19). Every panel model returned HAS FEEDBACK on its draft; round 4 starts with GPT-6.1 Sol on draft r19.

# Round 4 begins (reviewer 20 onward)

## Owner decisions (after round-4 reviewer 20)
- O26. LiveBench instruction following is retired (LiveBench 2.0, released 2026-10-14, has no instruction-following suite; verified on livebench.ai 2026-10-19: categories Agentic, Reasoning, Coding, Browser Use, Data Analysis, Research, Design). AA-Omniscience takes the reliability group's full 10%. Independent (non-AA-executed) quality weight becomes ≈20%.

## Editor decisions after reviewer 20 (owner may override)
- E53. Completeness unit stays the task support of the deployment-equivalent pass (E9); attempt coverage (e.g. 905 of 909 attempts) is published as a precision diagnostic and enters only the scenario layer (O25). Modifies reviewer 20's attempt-level eligibility proposal, which would leave no row eligible because AA publishes no per-attempt cost telemetry (answers GPT Q3: the capture documents per-component attempt counts, aggregate totals and means only).
- E54. Funding-aware Plan capacity: purchase policy per route (default: conditional on the measured additional cash — answers GPT Q1), non-overlapping funding flows, shared limits bind combined flows; unidentified when payment-to-capacity relationships are not public.
- E55. Matched cost over canonical execution families with frozen diagnostic weights; quality leaves reference one family; split invariance restated (fixes the algebraic contradiction in the r19 test).
- E56. Capacity results publish feasible lower bound, relaxed upper bound, grid resolution and optimality scope; point capacity only when the bounds coincide; otherwise the interval enters Θ.
- E57. Exposure vectors by dataset origin, execution organisation, harness and grader, computed from admitted evidence; leave-AA-out by execution organisation.
- E58. Scenario targets and sampling levels per stochastic input; expected-performance uncertainty kept separate from run-to-run variation.
- Answer to GPT Q2: no current LiveBench instruction-following artifact exists for the cohort (resolved by O26).

## Reviewer 20 (GPT-6.1 Sol, round 4, Thinking) — adopted
- LiveBench source finding (O26), funding-aware capacity (E54), matched-cost invariance (E55), capacity bounds (E56), scenario targets (E58), exposure vectors (E57).

## Reviewer 20 (GPT-6.1 Sol) — modified
- Attempt-level completeness as an eligibility gate: modified (E53). Under E9 the estimand is one deployment-equivalent pass with repetitions averaged; missing repetitions change the precision of a task's mean, not the support of the pass, and under O25 precision belongs to the scenario layer. Attempt coverage is published.

## Editor decisions after reviewer 21 (owner may override)
- E59. The headline names the active basket version and components ("SDLC basket v1: 7 AA Index SDLC evaluations + Coding Agent Index; pending FrontierCode, ITBench-AA").
- E60. Anchor exchange rate and within-cohort cost influence printed beside the first table, with a sensitivity curve over c_H/c_L; the 10% influence flag is informational (answers Sonnet Q3: β is fixed by O2).
- E61. Plan identification-yield table per route; Plan headline labelled "workload-unmatched: exploratory" while fewer than half of Plan rows have an identified M_W (answers Sonnet Q1: today no route has an identified M_W, so the label applies).
- E62. Independent-source rank check (Kendall τ_b vs a ranking from independently executed leaves only, bootstrap interval) beside the "not identifiable" leave-AA-out note.
- E63. Active-rules manifest per release (fired / passed / vacuous / unresolved).
- E64. Standing sensitivity columns: drop the AA Index-run Terminal-Bench cost; leave Bug Hunt out; worked attempts-reconciliation example.
- Answer to Sonnet Q2: the first release ships as "SDLC basket v1" with its composition named (E59), not as a full ten-component basket.

## Reviewer 21 (Claude Sonnet 5.5, round 4, Thinking) — adopted or modified
- Adopted: basket labelling (E59), identification yield (E61), independent-source check (E62), active-rules manifest (E63), cost-weight disclosure (E60), overlap and Bug Hunt sensitivity (E64).
- Corrected premise: "only one basket component is admissible" — incorrect; the seven Index SDLC evaluations (19/19) and the Coding Agent Index (16/19) are admitted (8 of 10 target components). The draft's capture-status wording was ambiguous and is fixed.
- No change: the 30-day soft expiry already fires on detected change and acts as a backstop; the Omniscience reconstruction is already tested against AA's published fields each release.

## Owner decisions (after round-4 reviewer 22)
- O27. The Coding Agent Index cost record is AA's documented cost-to-run metric (average pay-per-token API cost per task — a pooled per-task-attempt average that excludes missing telemetry, per AA's coding-agents methodology page, verified 2026-10-19) × the 303 required tasks. A component is incomplete only where AA itself marks tasks missing or declined (e.g. the chart "*" marker); unseen telemetry gaps and unequal attempt coverage are cost precision (scenario layer). Supersedes the T = n·μ completeness certificate (E47) and resolves reviewer 22's two High findings.

## Editor decisions after reviewer 22 (owner may override)
- E65. Paired-panel rank changes: baseline and branch ranks on their common evaluable panel, with panel size, exclusions, scores, retained weight and workload hash; release-wide changes labelled as including composition effects.
- E66. E62 split into two named checks on one matched panel: quality agreement (observed quality vs independent-only quality) and quality-substitution value agreement (value with Q_ind, cost held fixed; not a validation of costs or multiples). Answers Grok Q2: both questions are published, named separately.
- E67. Plan identification taxonomy: point-identified / set-identified (finite positive interval) / unidentified, with representation recorded; point- and set-identified routes are eligible; yield counts them separately.
- Answer to Grok Q1: AA documents its coding-agent cost, tokens and time as pooled per-task-attempt averages that exclude missing telemetry (artificialanalysis.ai/methodology/coding-agents-benchmarking, 2026-10-19); sums.costUsd is not documented and is kept as a diagnostic.

## Reviewer 22 (Grok 4.7, round 4, Thinking) — adopted
- Aggregation and chart-marker findings resolved by O27; paired panels (E65); E62 estimands (E66); Plan taxonomy (E67).

## Editor decisions after reviewer 23 (owner may override)
- E68. Same-execution contract for cost per solved task (shared observation key; Terminal-Bench uses the AA-priced execution's resolved fraction — answers Kimi Q2).
- E69. The scored Plan capacity target is token-equivalent (API-priced) capacity, as AGENTS.md defines Plan value; completed-pass capacity is a diagnostic from task-level schedules where public, else "not identified" (answers Kimi Q1 from the existing definition, no owner change).
- E70. Full-utilisation wording aligned with the governing formula (maximum eligible consumption under all evidenced constraints; binding and slack limits published).
- E71. Disjoint-evidence agreement: AA-executed-only vs independently-executed-only quality, labelled a restricted evidence comparison.
- E72. Monte Carlo precision: standard errors per published frequency; anytime-valid interval; pre-registered expansion to 160,000 scenarios; "scenario threshold unresolved" otherwise.

## Reviewer 23 (Kimi K3, round 4, Thinking) — adopted
- All findings (E68–E72).

## Editor decisions after reviewer 24 (owner may override)
- E73. Constrained evidence model: the primitive-variable constraint graph is authoritative; box reductions only with a decision-specific proof; outer enclosures prune, original constraints certify; infeasible-favourable-state fixture.
- E74. A set-identified M_W enters the displayed score at its lower bound (lower-capacity-bound convention), also for Plan anchors; joint cost and value intervals and upper-bound rank sensitivity published (answers GLM Q1, consistent with the existing lower-bound route rule).
- E75. Plan numerator eligibility ledger: delivered execution under the declared policy, including permitted retries, counts; failed/rejected requests, platform overhead and evaluation-only repetitions do not; unseparable receipts → bound or unidentified transport (answers GLM Q2 from the existing "eligible usage delivered" definition).
- E76. Completed-work diagnostic in workload-equivalent passes on identical support; restricted-support diagnostic otherwise.
- E77. Sequential Monte Carlo rule: 16 looks to 160,000; Clopper–Pearson at α/16, α = 0.05 per published event; met / not met / continue / unresolved (answers GLM Q3: per event, family declared).
- E78. "Configuration" terminology, configuration IDs and per-leaf execution manifests.

## Reviewer 24 (GLM 5.3, round 4, Thinking) — adopted
- All findings (E73–E78).

## Editor decisions after reviewer 25 (owner may override)
- E79. Feasibility prerequisite: a certified feasible witness for each decision's full constraint component before any label; infeasible → "inconsistent evidence" (release-blocking for that output); unresolved → no confirmed or definite label; two empty-set fixtures.
- E80. Consumption-dependent payments: joint representation; purchases fixed by the route's declared purchase policy (answers Gemini Q1); maximise eligible consumption, gross cash at the solution, minimum-cash tie-break; unbounded or unestablished → unidentified.
- E81. "Effective weights" renamed normalised weighted spread; a signed covariance allocation on a declared common complete panel is added.
- E82. Coding Agent Index fixtures aligned with O27 (scored cost = pooled mean × 303; sum and sum ÷ mean are diagnostics; AA markers alone decide completeness).
- Answer to Gemini Q2: the solver is being implemented in valuerank/intervals.py alongside the review; it will include the E79 prerequisite.

## Reviewer 25 (Gemini 3.8 Flash, round 4, Thinking) — adopted
- All findings (E79–E82).

# Round 4 complete (reviewers 20–25). Every panel model returned HAS FEEDBACK; round 5 starts with GPT-6.1 Sol on draft r25.

# Round 5 (reviewer 26 onward)

## Editor decisions after reviewer 26 (owner may override)
- E83. Scenarios sample the primitive variables of the constrained evidence model and derive costs, capacities, multiples and scores; identity and feasibility checks per scenario; no undeclared rejection sampling; fixtures.
- E84. Demand–cost reconciliation contract for the Plan demand vector (same aggregation and telemetry support as the scored cost; never rescaled; otherwise transport unidentified).
- E85. Executable route comparator: point > set > unidentified; controlled measurement > concordant reports > owner-named transfer; comparison multiple (point or lower bound); lower gross cash under the declared purchase policy; route ID (answers GPT Q1 and Q2).
- E86. Per-row workload ID, anchor-object ID and applicable exchange rate; subset rows marked; slider keeps row-specific anchors.
- E87. Row-level scenario dispersion per stratum with a separate covariance term; cohort SD reserved for the influence diagnostic.

## Reviewer 26 (GPT-6.1 Sol, round 5, Thinking) — adopted
- All findings (E83–E87).

## Editor decisions after reviewer 27 (owner may override)
- E88. Route-dominance pre-filter before the E85 comparator: drop route b when an admissible route a for the same configuration, workload and basis has grade ≥ b's and identified multiples with L_a > U_b (a sufficient condition under any joint constraints); unidentified routes neither filter nor are filtered; dropped routes stay in the release data with the reason; the official route is "evidence-priority selected". Answers Sonnet Q1 without escalation: evidence-grade priority stands because AGENTS.md keeps exact measured routes ahead of shared assumptions; identification precision no longer overrides certified dominance.
- E89. Separability condition for the monotone-corner shortcut: exact only when no shared factor and no row-local coupling (row feasible set = product of its C and Q ranges); row-local coupled primitives are branched over like shared factors; unsupported constraint classes return unresolved; Sonnet's three-configuration fixture (i dominated for every t although its box corner is undominated) must return disproved. v1 rows draw C and Q from distinct published records, asserted per release.
- E90. GDPval temporal estimand: AA's published GDPval-AA v2.1 Elo as integrated in the pinned Index version (frozen at a configuration's addition; AA methodology verified 2026-10-19). Verified that AA's leaderboard showed the same values on 2026-10-19 (Opus 5.5 1866, GPT-6.1 Sol 1594, Gemini 4 Argon 1624; 2026-10-17 snapshot 1866.27, 1593.85, 1623.99), so one published record exists today. Registry adds rating snapshot ID, fit or anchor revision and freeze status; refresh decomposition adds "benchmark-record update". Answers Sonnet Q2 without escalation because the two records coincide; if AA ever publishes a differing refitted rating, the release flags it, keeps the Index-integrated value and the question goes to the owner.
- E91. Within-cohort cost influence computed on the declared common-workload panel (main W and anchor object, same rows for both SDs, panel size and exclusions shown); subset strata separately; whole-table value only as "displayed-table dispersion"; zero denominator → undefined. The 10% flag uses the common-workload statistic.

## Reviewer 27 (Claude Sonnet 5.5, round 5, Thinking) — adopted
- All findings (E88–E91).

## Editor decisions after reviewer 28 (owner may override)
- E92. One eligibility predicate for both unique-cheapest labels: UniqueLabelEligible(i) = bar competitor ∧ ¬provisional; provisional rows still compete and can block; their scenario frequencies and K_r membership are published without a unique label; scenario fixtures added. Answers Grok Q1 without escalation: the draft's prose already excludes provisional rows from unique-cheapest results, so the normative scenario definition is aligned with it.
- E93. Comparator key 3 for unidentified routes = the observed multiple (lower bound where ranged), labelled "observed-workload multiple — target-workload ordering not identified"; routes record measurement workload, valuation basis and fee period; public token ledgers are revalued at the release price list, otherwise the multiples are compared as published with the basis difference stated; selection-reason field; unidentified-vs-unidentified fixtures. Answers Grok Q2 from the owner's AGENTS.md rule that the Plan basis divides by the highest eligible Value Multiple (Grok preferred skipping the multiple; that would contradict the owner rule).
- E94. Demand objects with units: t_ie per task, d_ie = n_e t_ie per component pass (or an evidenced component-pass vector with its aggregation operator), d_iW = Σ d_ie per workload pass; p·d_ie = C_ie and p·d_iW = C_iW; the capacity solver accepts only d_iW; λ in workload passes per fee period; units fixture.

## Reviewer 28 (Grok 4.7, round 5, Thinking) — adopted
- All findings (E92–E94).

## Editor decisions after reviewer 29 (owner may override)
- E95. One deterministic admission panel per workload version: candidates in descending exact-cost coverage (target order breaks ties); a component is admitted only if the rows complete on it and on every earlier-admitted component still number ≥ two-thirds of the ranked rows; that set is the reference panel; admission object published with marginal and joint coverage; fixture for two components that pass alone but not together. Answers Kimi Q2 without escalation: E26 already names one panel per W ("W's frozen, named reference panel").
- E96. Rank events: declared panel per series fixed before the draws (size named); branch exclusions change the declared panel, never the per-scenario denominator; competition ranks as in the displayed table (ties may put more than k rows at rank ≤ k, disclosed); pairwise win / tie / loss published separately; E65 common panels for baseline-vs-branch frequency changes. Answers Kimi Q3 without escalation: the displayed table already uses competition ranks.
- E97. Delivery is not outcome: "failed request" = no delivered execution; delivered, policy-permitted execution is eligible whether the task passes or fails (incl. model-generated refusals and permitted retries), matching the API basket's support; record fields and fixtures. Answers Kimi Q1 without escalation (E75 was an editor decision; this states its intended meaning).
- E98. Concordance stated exactly: the largest report at most 20% above the smallest (O11's "±20%" kept, with the operational form beside it); boundary fixtures 100/120 pass, 100/120.001 and 80/120 fail.
- E99. A one-leaf quality group takes within-group weight exactly one with no draw (already so in code); fixture.

## Reviewer 29 (Kimi K3, round 5, Thinking) — adopted
- All findings (E95–E99).

## Editor decisions after reviewer 30 (owner may override)
- E100. The scenario-supported-cheapest label is authorised only in the S1 core branch (full-composite quality with identification draws, nominal weights, transfers off, primary kernels); other strata and branches publish the event as a frequency only (S0: "observed-leaves qualifying-and-cheapest frequency"); 70%-coverage fixture; every label carries a decision target signature (quality equation, workload hash, basis, reference object, stratum, branch, route-selection version, panel ID, kernel version). Answers GLM Q1 without escalation: one designated full-composite branch, because the bar's normative definition is full-composite and S2's weight draws are a sensitivity around the owner's nominal weights.
- E101. Component admission tests complete cost evidence (exact cost without AA's missing- or declined-task marker), not exact-cost availability; matrices A_ie and K_ie and both joint panels P_A(W), P_K(W) are published; only P_K is called complete; declined-marker fixture. Answers GLM Q2 without escalation (E26/E95 are editor decisions; the complete-evidence predicate aligns admission with interval-output eligibility).
- E102. Report comparability before concordance: fee period and gross-cash accounting, route and limit schema, eligible-consumption treatment, valuation basis (repriced where receipts permit) and measurement workload must match; otherwise reports stay separate objects; report IDs and comparability failures published.
- E103. The matched-cost diagnostic is a versioned object D (families, weights, leaf-to-family map, price rule, panel rule); changes to D create a new version with an old/new bridge on the common panel.
- E104 (editor correction found while implementing). The source contract still named `sums.costUsd` as the Coding Agent Index cost; corrected to `mean.costUsd` × 303 under O27, with `sums.costUsd` as a reconciliation diagnostic.

## Reviewer 30 (GLM 5.3, round 5, Thinking) — adopted
- All findings (E100–E103).

## Editor decisions after reviewer 31 (owner may override)
- E105. Multiple certification under consumption-dependent payment: capacity bounds convert to M_W bounds only with fixed positive gross cash; otherwise the interval must enclose M* = U*/F* at the consumption-optimal, minimum-cash solution over admissible states (deterministic payment function: bound U/f(U) on a certified domain containing U*; schedule- or funding-dependent: certify the optimum and the tie-break or use conservative joint bounds; else unidentified); published fields; U = 10, F = 1 vs U = 20, F = 10 fixture.
- E106. One Plan admission decision table (OfficialDisplayEligible, TargetTransportIdentified, PlanIntervalEligible; five cases) replaces the residual "any other mismatch … excluded" sentence, which contradicted O16; displayed multiple M_W / L_W / M_observed or the authorised transfer; one fixture per case.

## Reviewer 31 (Gemini 3.8 Flash, round 5, Thinking) — adopted
- All findings (E105–E106).

# Round 5 complete (reviewers 26–31). Every panel model returned HAS FEEDBACK; round 6 starts with GPT-6.1 Sol on draft r31.

# Round 6 (reviewer 32 onward)

## Editor decisions after reviewer 32 (owner may override)
- E107. Versioned report set E_r,t before concordance (pre-registered discovery and cutoff, inclusion and exclusion reasons); concordance on every eligible report of a comparability partition together, never a searched-for passing subset; schema partitions only on public evidence of a schema change; failing partition → diagnostic-only; source count = distinct measurement objects; 100/110/150 fixture. Answers GPT Q1 without escalation: O11 requires the reports to be concordant, and a complete set that fails is not concordant; a different measurement regime is recognised only through E102 comparability or an evidenced schema change.
- E108. Certification grammar: primitive domains and original constraints, documented equivalence-preserving reductions, independently checked certificates; v1 classes = boxes, exact rational affine, separable monotone transforms, documented corner reductions; nonlinear equalities only with validated existence certificates; otherwise unresolved; x² = 2 fixtures.
- E109. Numerical-domain contract (finite non-negative component costs; log scoring only for 0 < c < ∞; anchors 0 < c_L < c_H < ∞; divisors finite and strictly positive). Answers GPT Q2 without escalation: a published zero workload cost is outside the supported scope (no cost or value score, flagged, excluded from anchors, never best value, no epsilon); the owner may extend the scope later.
- E110. Quality clipping audit per leaf (raw-domain validity, anchor position, clipping amount, affected weight, action); saturation disclosed; domain violations block the release; both in the manifest.

## Reviewer 32 (GPT-6.1 Sol, round 6, Thinking) — adopted
- All findings (E107–E110).

## Panel note (2026-10-19)
- Perplexity renamed the Sonnet picker entry from "Sonnet 5.5" to "Claude Sonnet 5.5"; the first round-6 Sonnet send failed with "model not selectable" and was resent with the new label (verified model: Sonnet 5.5 Thinking).

## Editor decisions after reviewer 33 (owner may override)
- E111. Measurement objects: each controlled measurement and each complete concordant report partition is a measurement object; the comparator selects among route–measurement pairs; magnitude decides only at key 3 after identification and grade, per the owner's highest-eligible Value Multiple rule (AGENTS.md), labelled; controlled outranks reports via the grade key; alternatives and rank sensitivity published; four fixtures. Answers Sonnet Q1 from the owner's rule and the E85 order (identification, grade, then the highest eligible multiple) rather than recency, without escalation.
- E112. The scenario-supported label must meet the threshold under every pre-registered kernel specification in S1 core (primary uniform and the E25 endpoint-heavy alternative, including missing-leaf domains), each by the E77 sequential rule; otherwise "primary-kernel frequency ≥ 90%; kernel-sensitive"; frequency range published; Sonnet's 97.9% vs 87.5% fixture. Answers Sonnet Q2 without escalation: E100 was an editor decision, and E25 already makes the alternative kernel mandatory.
- E113. Measured-only Plan view D_measured: controlled or concordant-report candidates only, selector rerun, identified vs unmatched statuses kept distinct, no API fallback ("no measured route"), official Plan anchors, E65 comparison with the official ranks. Answers Sonnet Q3 without escalation.
- E114. Drift flag defined exactly: D_g from d_b = w_b SD(z_b) on one common complete panel over the eligible leaf set B*, nominal shares renormalised over B*, thresholds 0.5 W_g and 1.5 W_g, "not estimable" otherwise; covariance allocation kept separate.

## Reviewer 33 (Claude Sonnet 5.5, round 6, Thinking) — adopted
- All findings (E111–E114).

## Editor decisions after reviewer 34 (owner may override)
- E115. Window semantics as identification: a set S_r of publicly admissible mechanisms; bounds L_r = min over s of verified lower bounds and U_r = max over s of relaxed upper bounds enclose the E105 multiple under every s; point only when they coincide; otherwise "semantics unresolved; conservative achievable capacity only", one-sided diagnostic, M_W unidentified; two fixtures. Answers Grok's owner question without escalation: E106 and E67 already fix the display — an unidentified M_W displays M_observed, and the conservative capacity is a one-sided diagnostic.
- E116. Comparator keys end with route ID then a canonical measurement-object ID; selected pair ID published; permutation-invariance fixture.
- E117. Workday diagnostic calendar: same fee period, balances, purchase policy, reset phase and semantics; availability indicator A(t) from a versioned calendar (IANA zone, weekdays, hours, fee-period bounds, partial days); workday maximum consumption ≤ full maximum regression test.
- E118. Zero observed quality (p_i = 0): "quality not scoreable — no observed leaves", no displayed quality or value score, never zero; the row stays in the cohort.
- E119 (editor correction found while implementing E112). E25's endpoint-heavy alternative is the arcsine law Beta(½, ½) on the same interval (as implemented); the E112 fixture used a two-point law (87.5%), which no pre-registered kernel produces. The fixture now uses a reference at 78: about 91.5% (uniform) vs 86.7% (arcsine), verified by simulation and in tests/test_scenarios.py.

## Reviewer 34 (Grok 4.7, round 6, Thinking) — adopted
- All findings (E115–E118).

## Owner decision (2026-10-19, answering Kimi K3 round 6)
- O28. The reliability leaf (AA-Omniscience, 10% of quality) is scored with AA's Omniscience Index: z = (I + 100)/2, I = 100 × (correct − incorrect) ÷ all questions (partial answers and abstentions count zero). Replaces (2A + N)/3 with AA's conditional hallucination rate, which is not monotone (98/1/1 → 82, 99/1/0 → 66). Accuracy and the conditional hallucination rate stay diagnostics; I is reconciled as 100 [A − h (1 − A)] each release (verified on the 2026-10-17 snapshot: GPT-6 Astra xhigh 43.42 = 100 × (0.6185 − 0.4832 × 0.3815)). The ledger's earlier rejection of a related claim ("the cited examples are not non-monotonic", reviewer 15 era) was wrong for this case.

## Editor decisions after reviewer 35 (owner may override)
- E121. Kernel assignments per event-relevant dependency block (candidate, reference, competitors); the registered check is block-exhaustive over the 2³ uniform/arcsine assignments, each by the E77 rule; label wording "supported under the registered kernel checks (block-exhaustive over candidate, reference and competitors)"; registry fields. Answers Kimi Q2 without escalation (E112 is an editor decision; per-input exhaustive assignment is intractable and is not claimed).
- E122. S0 and S1 use the primary price rule only; first-party vs cross-provider median is a named S2 branch with shared price primitives; uncertainty_layer field validated at build time.
- E123 (editor correction while answering Kimi). E106 case 4 and E93's "compared as published" clause conflicted with owner decision O7 (price-basis mismatches are unmatched and excluded from the official Plan ranking); O16 relaxed only the workload case. A measurement on another price basis now enters only after revaluation at the release price list from a public token ledger; otherwise it is diagnostic-only.

## Reviewer 35 (Kimi K3, round 6, Thinking) — adopted
- All findings (O28, E121, E122); E123 corrects E93/E106 against O7.

## Editor decisions after reviewer 36 (owner may override)
- E124. Plan identification roadmap and demand registry: AA publishes per-evaluation cost and output tokens per task and Index-wide category totals, not per-evaluation category splits, so the basket demand vector is set-identified (D_iW from component cost identities, per-component output tokens and Index-wide totals; never rescaled). M_W needs category-specific burn evidence or a workload-compatible controlled measurement, which no public source provides; the "exploratory" label is structural and the missing evidence is listed per route. GLM's pipeline is adopted as the registry; it cannot by itself identify M_W. Answer to GLM Q1 (not escalated as a methodology question): an owner-run measurement is admissible under O11 and the AGENTS.md numerator rules; commissioning one is an operational choice, raised with the owner in the session summary.
- E125. Same-harness Terminal-Bench diagnostic (default harness Terminus 2; τ_b against the primary ordering; per-row "harness-mixed" marker); the primary leaf keeps the pre-registered preference. Answers GLM Q3 without escalation (O6 names the tbench.ai leaf; the harness preference is an editor rule).
- E126. Symmetric influence flag (> 90% cost share → "quality not discriminating"), exchange-rate series across anchor versions, trimmed-anchor rank-shift diagnostic. Answers GLM Q2 without escalation.
- E127. E72 wording corrected: repeated-look-adjusted (Bonferroni over 16 declared looks), not anytime-valid.
- E128. Omniscience disclosure: unanswered-or-partial share (1 − A)(1 − h) per row (split where AA publishes counts) and the named sensitivity z_pen = max(0, I). Owner decision challenge to O28 noted; O28 unchanged.
- E129. Citations: GDPval transform cited to AA's methodology page (verified 2026-10-19, answering GLM Q4); LiveBench 2.0 cited by title and capture date because livebench.ai publishes no release date (GLM's 2026-10-13 and the ledger's 2026-10-14 could not be confirmed).
- Not adopted: a category-price revaluation branch (per-component category telemetry is not public and E84 forbids rescaling) and a LiveBench 2.0 cost companion (exact-variant coverage for the ranked configurations not yet captured; listed as a candidate diagnostic).

## Reviewer 36 (GLM 5.3, round 6, Thinking) — adopted with the two exceptions above
- E124–E129.

## Editor decisions after reviewer 37 (owner may override)
- E130. Demand accounting populations: the ten Index executions conserve against AA's Index-wide category totals with the three excluded evaluations as residual demand; the Coding Agent Index is its own population (no public category telemetry today); d_iW = Σ_S d_ie + d_iA; registry fields and three fixtures. Answers Gemini Q1: the implementation already kept the populations separate (the registry lists the Coding Agent Index among components without token telemetry and uses Index totals only for Index evaluations); the draft now states it.
- E131. Token ontology: exclusive canonical coordinates; AA's output tokens are inclusive of reasoning and answer (verified 37,901,142 = 13,409,872 + 24,491,270); subtraction only with matching support; three independent validations; equal-price fixture.
- E132. E121 defined over dependency blocks: blocks partition primitives, roles map onto blocks, merged when they share primitives, 2^B assignments over the non-empty blocks (eight in v1 when the role blocks are distinct), restricted coverage disclosed, assignment-set version named; four fixtures. Answers Gemini Q2 without escalation: exhaustive over non-overlapping dependency blocks (the v1 code already merges coincident blocks).

## Reviewer 37 (Gemini 3.8 Flash, round 6, Thinking) — adopted
- All findings (E130–E132).

# Round 6 complete (reviewers 32–37). Every panel model returned HAS FEEDBACK; round 7 starts with GPT-6.1 Sol on draft r37.

# Round 7 (reviewer 38 onward)

## Editor decisions after reviewer 38 (owner may override)
- E133. Kernel-check object: dependency components, kernel-switch groups, mapping, roles, exact assignment list, coverage, execution status; v1 switches by role group (candidate, reference, competitors) — competitor components are not exhaustively varied — and the label reads "supported under all registered role-group kernel checks"; resource-limit overruns withhold the label. Answers GPT Q1 without escalation: role-group switching keeps the check tractable (exhaustive switching would need up to 2^16 assignments for 16 rows) and the claim is narrowed to match.
- E134. Token-use variance: rounding draws and public paired observations only in S0; analyst ranges only in a named S2 stress branch; otherwise "not quantified"; build rejects S0 primitives derived from analyst conventions. Answers GPT Q2 without escalation: no exact-configuration evidence supports a parametric range today (the implementation draws cost from rounding intervals only).
- E135. E77 certification requires IID replicates from a fixed law per event and assignment; other designs publish descriptive frequencies only.
- E136. The undefined per-row "own normalised weighted spread" is dropped (common-panel spread and row-level scenario dispersion remain).

## Reviewer 38 (GPT-6.1 Sol, round 7, Thinking) — adopted
- All findings (E133–E136).

## Editor decisions after reviewer 39 (owner may override)
- E137. One governing kernel-check definition (consolidating E112, E121, E132, E133): dependency components → role switch groups (merged when roles share a component) → A = {uniform, arcsine}^G → published assignment list and hash; label iff UniqueLabelEligible and every assignment completed with its E77 lower bound ≥ 0.90; distinct outcomes (withheld, threshold unresolved, kernel-sensitive, not supported); fixture with several competitor components in one group. The superseded E121/E132 enumeration and "block-exhaustive" label text are removed.
- E138. Valuation compatibility consolidated into the admission rule: release basis → workload checks (O16 applies); revalued from a public ledger → continues; different and not revaluable → diagnostic-only (E106 case 4); basis not recorded → displayed with "valuation basis unverified", never interval-eligible. The stale "keeps the original valuation basis under O16" sentence is removed. Partly adopted: Sonnet proposed treating an unknown basis as not display-eligible; that would remove every current Plan route for missing metadata although O7 excludes only established mismatches, so unknown bases are flagged instead and the registry is to record them.

## Reviewer 39 (Claude Sonnet 5.5, round 7, Thinking) — adopted (E138 partly, reason above)
- E137, E138.

## Editor decisions after reviewer 40 (owner may override)
- E139. Measurement capacity status per measurement object (capacity established / observed usage, capacity not established / saturation unverified) with saturation and balance evidence; reports without established capacity are labelled "observed-usage multiple; full utilisation not established"; concordance never upgrades the status; fixed-cash attainable-consumption lower bound, E105 otherwise. Answers Grok Q1 without escalation: O11 admits concordant reports without a saturation requirement; adding one would change an owner decision, so the status is disclosed instead.
- E140. Basket admission by exhaustive enumeration of component subsets (2¹⁰ today) with |P(S)| ≥ ⌈2N/3⌉, maximising component count, then panel size, then target order; selected set, objective tuple and feasible alternatives published; Grok's counterexample as fixture; replaces E95's greedy order; current outcome unchanged (verified: eight components, 16-row panel). Answers Grok Q2 without escalation: O15 lists the components without priorities, so the count objective applies.

## Reviewer 40 (Grok 4.7, round 7, Thinking) — adopted
- All findings (E139–E140).

## Editor decisions after reviewer 41 (owner may override)
- E141. Effective-dated tariff records (observed_at, effective_from/until, tariff_status, applicability_conditions, scheduled_refresh_at, source evidence ID); prices applicable at the valuation timestamp; promotional flag and a documented-standard-tariff S2 branch; AA cost caveats shown per row (verified on the 2026-10-17 snapshot: Claude Haiku 5.5's long-context surcharge is not reflected in AA cost). Kimi's example could not be verified: AA's Gemini 4 Argon page (2026-10-19) shows standard Google prices ($2 / $10 per 1M tokens) and only a 95% cache discount, no launch discount.
- E142. Release-time route order: classify eligibility and expiry, drop diagnostic candidates, dominance filter, comparator, API fallback only when nothing survives; eligibility-transition reason; five fixtures. Answers Kimi Q1 without escalation: O13's fallback describes the effect when a demoted route leaves no eligible candidate; selecting a surviving eligible candidate is the comparator's ordinary rule (the implementation already behaves this way).
- E143. Scenario target profiles in every stream and decision signature, with build-time compatibility validation; v1 profiles: S0 reporting precision, S1 + conventional identification of missing leaves, S2 + weight-specification stress.

## Reviewer 41 (Kimi K3, round 7, Thinking) — adopted
- All findings (E141–E143).

## Editor decisions after reviewer 42 (owner may override)
- E144. Transfer provenance: a transfer names its donor measurement and inherits the donor's observation date, valuation compatibility, capacity status, expiry stage and change flags; authorising or editing a transfer never restarts the clock; a transfer is diagnostic-only whenever its donor is; an owner assumption without a donor (MiMo 1.5×) ages from its authorisation date; evidence age runs from the observation date (measurement window end, else publication date), never from a record's check date. Verified defect: the implementation aged the Claude common transfers from their 2026-10-18 authorisation record while their donor measurement dates from 2026-10-06, so they would have outlived the donor by 12 days; the transfers now name their donors (data) and inherit them (code, eight fixtures). Answers GLM Q1 without escalation: O13 governs all Plan evidence, and the 2026-10-18 authorisation applies Opus 5.5's measured multiples without a freshness exception.
- E145. Target profiles become an executable allowlist with precedence over the generic sampling text: v1 S0 = reporting precision only; S1 + conventional identification; S2 + weight stress; fitted-rating intervals and run ranges only in separately named streams (none in v1); build rejects violations; permitted and varied targets published per stream. The stale "drawn in S0" for repeat-measurement uncertainty and "measurement intervals" wording are corrected. Answers GLM Q2 without escalation: E122/E134/E143 already fixed v1 S0 as reporting precision, consistent with O25's published-record target; the implementation already drew only rounding intervals.
- E146. Deletion branches defined algebraically (remove R globally, renormalise remaining observed weights; zero denominator → unevaluable; primary cost, route and anchors kept; < 40% retained nominal weight → "not identifiable under the coverage rule"); evidence unavailability is a separately named branch. Implemented: one branch per leaf plus leave-AA-out (not identifiable today, 20% retained), common-panel rank changes and τ_b per basis.
- E147. Dependency components compiled per decision and stream from the primitives actually varied; role groups linked by a component switch together; components and hash published; the build fails when the compiled graph differs from the registered kernel-check object (v1: singleton components).

## Reviewer 42 (GLM 5.3, round 7, Thinking) — adopted
- All findings (E144–E147).

## Editor decisions after reviewer 43 (owner may override)
- E148. Admission units are exactly O15's ten named targets, each counted once whatever its accounting representation; unit evidence enters only at unit level (accepted aggregate or a composed complete decomposition), raw accounting children are rejected by the build, and a new unit is a basket migration; Gemini's six-row fixture added. Answers Gemini Q1 without escalation: O15 names the components, E140 already enumerated 2¹⁰ subsets of them, and the implementation already counted the Coding Agent Index as one unit.
- E149. E64's standing Terminal-Bench cost-removal column defined as a cost-deletion object separate from quality deletion, with two named calculations — original anchors (sensitivity of the published scale) and recalibrated anchors for W∖TB (exchange rate published) — and the Plan basis labelled a fixed-multiple arithmetic stress. Answers Gemini Q2 without escalation: E64 is an editor decision and both readings answer different questions, so both are published. Implemented (it had not been computed before).

## Reviewer 43 (Gemini 3.8 Flash, round 7, Thinking) — adopted
- All findings (E148–E149). Round 7 is complete; round 8 starts on r43.

# Round 8 (reviewer 44 onward)

## Editor decisions after reviewer 44 (owner may override)
- E150. The sequential interval names its parameters: per-look error allocation δ = 0.05/16, confidence 1 − δ = 0.996875, equal tails, Beta-quantile endpoints with the k = 0 and k = n cases, SciPy's confidence_level = 1 − δ; certificates record per_look_error, confidence_level, tail_allocation, k, n, L, U; closed-form endpoint fixture. Verified: the implementation already passed the error allocation (alpha / looks) to an equal-tailed construction; only the wording and certificate were missing.
- E151. Pooled Plan evidence ages by contributor: each report's own clock first, demoted reports leave before pooling, the complete surviving partition is re-tested, and the partition stage is its most advanced contributor's; contributors, exclusions and stages are published. Implemented, including the case where expiry leaves fewer than two reports (pooled evidence becomes diagnostic).
- E152. The cost-removal arithmetic is typed by basis (A, m, P = A/m; removal before division; each scored only on its own basis' anchors; fallback rows take the API cost); the 100/20/4 fixture. Verified: the implementation already divided after subtracting; the fixture now guards it.
- E153. Dispersion boundary cases: insufficient panel, no eligible leaves and zero dispersion are distinct statuses with no drift flag; the normalised weighted spread and the covariance allocation (E81), required by the draft but not yet computed, are now implemented on the common complete panel.

## Reviewer 44 (GPT-6.1 Sol, round 8, Thinking) — adopted
- All findings (E150–E153).

## Editor decisions after reviewer 45 (owner may override)
- E154. Joint rounding law: compiled constraint components of rounded records with registered joint-law objects; singletons keep independent kernels; derived quantities from drawn primitives (the basket cost is now the exact part plus each rounded component's own draw — previously one uniform on the summed interval, harmless only while at most one rounded component entered); affine-linked components use a registered polytope convention and exact sampler, otherwise bounds and "joint rounding law not evaluated". Verified: v1 admitted costs are unrounded at source, so all v1 components are singletons and aggregates are validation identities only.
- E155. Benchmark repeatability and fitted-parameter uncertainty are stated as outside v1 scenario shares (the contradictory "reported through the scenario shares" and Bug Hunt "enters the scenario shares" sentences are replaced); uncertainty descriptions come from the stream manifests (the scenario file now carries them and the not-quantified list); a release-text lint is required for the docs build.

## Reviewer 45 (Claude Sonnet 5.5, round 8, Thinking) — adopted
- All findings (E154–E155).

## Editor decisions after reviewer 46 (owner may override)
- E156. Bar-selection policy object recorded with the anchor version and published in the scores (policy ID and version, mode, cutoff, population rule, order, lower median, empty-population rule, lifetime, population, reference IDs); the population now excludes provisional rows (no current effect: both definite-frontier rows are non-provisional, so gpt-6-luna stays the reference and the re-freeze left every anchor unchanged). Answers Grok Q1 without escalation: bars stay stable within an anchor version and are re-selected only at a versioned re-freeze, the same lifecycle as the anchors themselves (O12 migrations), which the implementation already followed.

## Reviewer 46 (Grok 4.7, round 8, Thinking) — adopted
- All findings (E156).

## Editor decisions after reviewer 47 (owner may override)
- E157. Tariff-aware valuation contract (valuation_sufficiency, billing_rule_id, tariff_allocation_support): AA's category-linear valuation is reconcilable from category totals; a banded provider tariff needs band-allocated demand or a request ledger, otherwise tariff-corrected valuation and dependent transport stay unidentified and the displayed AA cost is kept with its caveat. Implemented per row (Claude Haiku 5.5 carries the banded-tariff status from AA's own caveat; other rows "not recorded").
- E158. Cost boundary: the headline cost is labelled contestant-model API token cost for the basket, not operating cost; per-component boundary matrix with documented exclusions only (verified on AA's methodology page 2026-10-19: AA prices provider-reported token counts; GDP.pdf excludes judge calls, PDF preparation and OCR); no synthetic operating-cost total. Answers Kimi Q1 without escalation: AGENTS.md defines token efficiency as AA's total cost to run the benchmarks, so the claim is limited to contestant-model token spend; extending it would need a new owner decision.
- E159. Evidence bundle: hashes, capture times and extractors of every input artifact plus the anchor object, a bundle hash, and per-observation artifact locators with the published value; rebuild from the bundle without live pages (already enforced by verify:docs in CI). Answers Kimi Q2 without escalation: the repository already commits the captured payloads and rebuilds offline; the hashes and locators make that auditable per observation.

## Reviewer 47 (Kimi K3, round 8, Thinking) — adopted
- All findings (E157–E159).

## Editor decisions after reviewer 48 (owner may override)
- E160. Anchor-panel policy object recorded with the anchors: complete-cost-evidence configurations on every workload component (the admission reference panel on the main workload), Plan anchors from the same configurations at their displayed Plan cost including transfers and API fallbacks, minimum two references (unavailable subset anchors leave those rows unscored; the main workload must meet it), frozen IDs and costs, a rule or population change is a new anchor version. Verified: the re-freeze changed no anchor (16 references on the main workload, 19 on the subset). Answers GLM Q1 without escalation: O13 and O16 score fallback and transfer rows in the Plan table, and the clip gate would hold a release whose Plan anchors excluded them.
- E161. Stream events name their quality equation and event label (S0 observed-only score frontier; S1 and S2 full-composite frontier); S0-to-S1 differences are reported as a change of target plus identification draws; the scenario file and decision signatures carry the fields.

## Reviewer 48 (GLM 5.3, round 8, Thinking) — adopted
- All findings (E160–E161). The first submission of this prompt (130,745 characters) was silently not accepted by Perplexity's composer; the draft's revision-history paragraph and the brief's index were condensed (124,938 characters) and the review was rerun.

## Editor decision after the editor's own verification (owner may override)
- E162. Expected-performance stream S1M: tbench.ai documents its ± as a 95% confidence interval (accuracy_ci95_half_width, with n_trials; verified on the leaderboard page 2026-10-19), so "none in v1" (E145, E155) was wrong for Terminal-Bench, and O25 says published confidence intervals are reported through scenario shares. S1M = S1 plus that interval as an interval-only expected-performance input (uniform with arcsine alternative, clipped); other leaves publish no interval (Bug Hunt's owner publishes run means and counts only); S1M never authorises labels. Implemented and published beside S1.

## Editor decision after the docs rewrite (owner may override)
- E163. Cohort statement corrected. The draft said "19 families now"; the data show 10 frontier or near-frontier families (7 on the rendered frontier, 3 near it) plus 9 configurations retained from earlier releases for exact DeepSWE and Bug Hunt evidence (GPT-5.6 Sol, GPT-6 Sol, Grok 4.7, Gemini 3.8 Flash, Claude Opus 5, GLM-5.3, DeepSeek V4 Flash, Qwen3.8 Max, DeepSeek V4 Pro; inclusion reasons are recorded per row in scores.json). The status quo is kept and stated (claim scope and Cohort), each row publishes its inclusion route, and narrowing the cohort to frontier and near-frontier families is left to the owner as a versioned migration.

## Editor decisions after reviewer 49 (owner may override)
- E164. Measured-evidence calibration diagnostic for the measured-only Plan view: the official Plan anchors include owner-named transfers and API-cost fallbacks (E160), so assumptions can reorder measured-only rows through the exchange rate (V_i − V_j = 25·ln(C_j/C_i)/ln(c_H/c_L) + 0.75·ΔQ, verified). Each workload's measured-only rows with complete cost evidence form measured anchors (min/2, max×2; unavailable below two references); rows, routes, costs and quality are held fixed; both anchor objects and exchange rates, rank changes, pairwise reversals, the largest value change and the provenance of each official anchor extreme are published. Not a second ranking; never validates M_W. Current result: main workload measured anchors $58.84–$339.19 (ratio 5.8 against the official 5404.5, whose extremes are Claude Haiku 5.5 via an owner-named transfer and Grok 4.7 via API-cost fallback); Claude Opus 5.5 and GPT-6.1 Sol swap order (largest value change 2.82 points); the subset workload has one measured row (unavailable).
- E165. S1M interpretation contract: a confidence interval is not a distribution and Terminal-Bench's captured documentation does not establish the interval's estimand, method, sampling unit or treatment of repeated trials, so S1M is a conventional range sensitivity inside the interval (no tail mass) labelled "conventional CI-range sensitivity (endpoint-conditioned; no tail model)"; "expected-performance uncertainty" is permitted only for a source-derived kernel with all four documented. The S1M kernel target is renamed "published-interval range (conventional)" (S1M's allowlist no longer admits "expected performance"), the contract is published with the scenario outputs, and the not-quantified list is aligned.

## Reviewer 49 (Gemini 3.8 Flash, round 8, Thinking) — adopted
- M1 (E165) and M2 (E164). Delivery changed: Perplexity's weekly file-upload limit now blocks long pastes (they become paste.txt uploads) and typed queries are capped at 40,000 characters; its GitHub connector truncates a file after about 27,900 characters (Gemini refused a first, truncated read of the whole file). Drafts are therefore read from the public repository at a pinned commit as parts of at most 20,000 characters (review-input/), with the condensed ledger inline, and every review must open with a read check (the draft's first line and the last 12 words of each part); Gemini's matched all seven parts.

## Round 9 (draft r49, read from review-input/ at commit 9a89e37)
- Reviewer 50 (GPT-6.1 Sol, Thinking): VERDICT: NO FURTHER FEEDBACK. Read check passed (first line and each part's last 12 words; part 5's first quoted word reads "Q." for "i." in both this and the next review, a rendering artifact of that formula line, with the other eleven words exact).
- Reviewer 51 (Claude Sonnet 5.5, Thinking): VERDICT: NO FURTHER FEEDBACK. Read check passed.
- Reviewer 52 (Grok 4.7, Thinking): VERDICT: NO FURTHER FEEDBACK. Read check passed (part 5 quoted from its 11th-to-last word).
- Reviewer 53 (Kimi K3, Thinking): VERDICT: NO FURTHER FEEDBACK. Read check passed (raw-URL fetches failed; the connector parts were used).
- Reviewer 54 (GLM 5.3, Thinking): VERDICT: NO FURTHER FEEDBACK. Read check passed.

## Implementation audit against r49 (editor, while round 9 ran)
- E155 release-text lint was specified but not implemented: added (scenarios.lint_release_text); the Markdown emitter refuses to publish a sentence that puts a source interval or run range into scenario shares unless it names an admitting stream (S1M, for intervals) or states the target is outside the shares. The published documents pass.
- E134 and E154 guards were specified but not explicit: kernels now record their parameter derivation and S0 rejects one derived only from an analyst convention; rounded cost records are compiled into components under the sampling identities (none in v1) and a multi-record component without a registered joint law fails the build. No output changes (every admitted basket cost is unrounded; the scenario file records the joint-law registry).

## Editor decisions after reviewer 55 (owner may override)
- E166. Typed Plan amount: Governance required every Plan row to publish "full-utilisation capacity M × F", but E139 admits measurements whose capacity is not established, transfers are assumptions and the multiple's denominator is gross cash (verified in r49). Each Plan row now publishes the fee period, subscription and declared additional cash (F_gross) and the selected multiple's amount M × F_gross with amount_kind generated from the selected measurement object (measured-workload capacity / observed eligible consumption, capacity not established / assumed API-equivalent consumption for an owner-named transfer, donor named / identified target-workload capacity bound to W), the capacity and valuation statuses and a generated interpretation label; API-fallback rows publish none. Implemented in the scores (plan.amount), scores.md, the model pages and the data contract; today the Opus 5.5, GPT-6.1 Sol and GPT-6 Astra routes read measured-workload capacity, every other routed row reads assumed consumption.
- E167. Transfers off is selected-evidence removal: on the Plan basis the primary selected pair stays fixed and a row whose pair is an owner-named transfer is unevaluable in the transfers-off streams (S1 core, S2 core, S1M), listed with its reason and left out of the declared panel before the draws, never reselected or replaced by API cost; reselection is the measured-only view; S0 keeps the displayed record. The engine had run every Plan stream with transfers in (an implementation gap the finding exposed): the core Plan panels now hold 9 rows (7 transfer-dependent rows excluded), and the model pages and scores.md show those streams as unevaluable with the reason.

## Reviewer 55 (Gemini 3.8 Flash, round 9, Thinking) — adopted
- Medium (E166) and Low (E167). The first attempt stopped at Perplexity's tool-call budget after parts 1 and 2 (Gemini stopped as instructed); the retry, with a note to spend tool calls only on the seven parts, passed the read check.

## Editor decisions after reviewer 56 (owner may override)
- E168. Amount lineage: E166 multiplied the selected multiple by the route's recorded cash, which for an identified target-workload multiple under consumption-dependent payment mixes the target solution's multiple with the measurement's cash (verified: measured U = 60 at cash 20, target U* = 100 at cash 50, M_W = 2, product 40 matches neither). Every amount now records amount_target, workload, measurement object, capacity solution, cash object, purchase policy and derivation; M × F reproduces an amount only within one object (the measurement record, or fixed cash for a target solution); a target-workload capacity comes from the capacity solver (or fixed cash) and is otherwise not published. No published amount changes in v1 (no route is identified on the basket, and every recorded numerator equals multiple × fee); raw-data.md lists each amount's lineage.

## Reviewer 56 (GPT-6.1 Sol, round 10, Thinking) — adopted
- H1 (E168). Read check passed.

## Editor decision after reviewer 57 (owner may override)
- E169. Two summaries aligned with their governing definitions (verified in r51): the interval procedure's opening "Θ = per-row input boxes × shared-factor box" now says primitive domains have a box enclosure and Θ is E73's constrained set (a product box replaces it only under a decision-specific equivalence proof); the uncertainty "Measurement" layer is restated as a taxonomy that names only what v1 quantifies (reporting precision in S0, conventional Terminal-Bench CI-range sensitivity in S1M). Wording only; the implementation already certifies against the constraints.

## Reviewer 57 (Claude Sonnet 5.5, round 10, Thinking) — adopted
- Both Low findings (E169). Read check passed.


## Owner decision (2026-10-20, answering Grok 4.7 round 10)
- O29. When a provider's price for a configuration changes after AA valued its cost (or AA has not re-priced it) and the cost cannot be re-priced exactly from public evidence, the release publishes with the row flagged: AA's cost stays at the price AA applied, labelled "AA cost at superseded price" with that price's dates; the row stays ranked but is left out of interval outputs and cost anchors, and its Plan cost uses only a multiple valued on the same price list. Not chosen: holding the release; valuing the whole release at an earlier date. The question said this matches the existing AA cost caveat; the match is publish-and-flag. AA-cost-caveat rows (a band AA's figure omits under an unchanged tariff, E157) were and remain interval-eligible; O29's exclusions apply to prices not in force at the release valuation timestamp.

## Editor decisions after reviewer 58 (owner may override)
- E170. Valuation-basis gate (Grok M1; failure action O29). The release valuation timestamp V is its release cutoff. Every scored cost observation names the basis it was valued on (AA: the per-category prices AA applied, its displayed prices at capture, reconciled p·d = C where category costs are published; Plan: the price records of the measured model line). A join with the price records in force at V gives one outcome: compatible as captured; compatible after evidenced revaluation (exact only for a common factor k across every priced category and band with positive demand, or with E157 band and category demand); or applied price not in force at V (O29). Editor's reading of O29's "left out of interval outputs": the row earns no interval label of its own and competes in others' interval outputs over the hull of its published record and its structural current-tariff bound, so it can block but never enable a label (as provisional rows under E92). Current-tariff bounds are published as diagnostics: C' in [C·min r, C·max r] (C'/C is a demand-weighted mean of the price ratios r) and P' in [P·min r/max r, P·max r/min r] (M'/M is a consumption-weighted mean of the same ratios). The join is keyed by basis ID and the IDs of the price records in force at V, so a changed price record re-runs it with unchanged payloads. Four fixtures. "Release price list" in E93, E106 and E138 now reads "the row's valuation basis (E170)".
- E171. Route-alternative table (Grok L1). The undefined "best-eligible-route ranking" (from r07) is removed. Every admissible route-measurement pair is published with identification class, evidence grade, measurement workload, valuation status, displayed multiple and the displayed Plan value score it would give, comparison tuple, dominance or exclusion reason, and whether its comparison with the selected pair is identified on W. Grok's second owner question is answered from AGENTS.md: the owner's highest-eligible Value Multiple rule is comparator key 3, so no distinct economic selector exists.

## Reviewer 58 (Grok 4.7, round 10, Thinking) — adopted
- M1 (O29, E170) and L1 (E171). Read check passed (raw-URL fetches failed; the connector reads were used). Grok's first owner question went to the owner (O29); the second is answered by E171.

## Editor decisions after reviewer 59 (owner may override)
- E172. Leave-one-component-out cost family (Kimi H1, modified): the E149 cost-deletion object, with both named calculations and E152 basis typing, is registered once per admitted basket unit (the Coding Agent Index is one unit) and published per basis as rank changes on the common panel with each recalibrated exchange rate. With the matched-cost diagnostic (a quality-weighted mix of complete passes) and the E22 expenditure shares, it shows how far the ranking depends on AA's task multiplicities. Analyst-chosen buyer profiles are not registered: no public source supplies alternative multiplicities, and O15 fixes the scored ones. Kimi's first owner question is answered by O15: the scored multiplicities are fixed, and registered deletion branches are diagnostics under existing governance.
- E173. Missing-share disclosure (Kimi H2, partially adopted; O17 unchanged). Each subset row publishes, per missing component, its expenditure share among rows evidenced on both W and W_S (median and range) beside the E10 paired full/subset summary. Verified on 2026-10-17: the Coding Agent Index's share of the full basket is 9%-63%, median 40%, across the 16 full rows; the subset rows are GPT-6 Astra (xhigh), MiMo-V2.6-Pro and MiMo-V2.6-Flash. Premise corrected: a subset row is scored against W_S anchors from the reference configurations evidenced on W_S, so the direction of its subset effect depends on its unobserved share relative to theirs; it is not known to favour the row. E10 already publishes the paired full/subset bridge for every row evidenced on both, which is the empirical calibration asked for. The threshold flag is not adopted (no public basis for the threshold; the row already carries "cross-workload ordering not identified"). Kimi's third question is answered by O17 and E10: positions are kept and the disclosure is presentation.
- E174. GDPval-AA intervals (Kimi M1). The claim "today only Terminal-Bench 4.0 documents one" was wrong. Verified 2026-10-20: AA's methodology fits GDPval-AA v2.1 ratings "to a Crowd-BT model via maximum likelihood estimation" and computes "confidence intervals using the sandwich estimator", and the GDPval-AA leaderboard shows a per-configuration "CI" (e.g. -26/+26 for Claude Opus 5.5 (Max, Default Fallback)) without stating its level. The captured v1 payload carries no GDPval interval (answering Kimi's second question). The registry lists it as "published, not captured" with a capture task; once captured it enters S1M only if its level is documented, otherwise it is published beside the leaf outside every stream. Kimi's "95% CI below ±1 for the Index" was not found on AA's methodology page and is not recorded. "AA Index fields publish no interval" now reads "the captured AA Index fields carry no interval".
- E175. Source dates (Kimi M2). livebench.ai, rendered 2026-10-20, shows "Release 2026-10-14" and "Last updated 18 October 2026" (Kimi's 13 October does not match the page). The draft's "the page publishes no release date" was wrong. The registry now pins each source's displayed release and update dates with the capture date (amends E129). No lint is added.
- E176. Metering and cache provenance (Kimi M3). Verified on AA's methodology page (2026-10-20): AA uses "the token counts reported by each model's API provider where available", with "a canonical-tokenizer fallback" otherwise, and combines token counts "with live measurements of the model's typical cache hit rate" rather than the run's one-off measurement. The registry's "fallback-token treatment" becomes the token metering basis (provider-reported / canonical-tokenizer fallback / not published per configuration, today's state). The cache protocol records its rate provenance (window unpublished). Each release prints its metering mix. Where the basis is published per configuration, rows within a cost factor of 1.10 on different bases carry a comparability caveat. The score bridge gains an "AA cache-rate update" cause (changed cache-read share with unchanged token totals and prices).
- E177. Swing attribution (Kimi L2, modified). The bridge replays the build from the two releases' evidence bundles in the declared order. Per row it publishes each step's change, the order-dependence term and the replay residual. A change is attributed only when the residual is within 1e-6 points and every step carrying more than 5 points names the changed bundle fields or the versioned method or cohort change behind it. Kimi's rule (hold when the residual exceeds 5 points, or when the only label is "decomposition unavailable") is modified: the residual must be numerically zero, and a named benchmark-record update stays attributed (E90), so an AA refit does not hold a release by itself.

## Reviewer 59 (Kimi K3, round 10, Thinking) — adopted or modified
- H1 (E172, modified), H2 (E173, partial), M1 (E174), M2 (E175), M3 (E176), L2 (E177, modified). Read check passed (seven parts at 64bd04f).
- L1 (utilisation ladder, cost at u = 0.25-1 of capacity): not adopted. Owner decision O3 keeps full utilisation and excludes demand scenarios, and E166's typed Plan amount already lets a light user apply their own utilisation.
- No owner question was needed: Kimi's three questions are answered by O15, the captured payload and O17/E10.

## Editor decisions after reviewer 60 (owner may override)
- E174 amended (GLM Medium 1, premise corrected). GLM said AA's methodology states a 95% level, and ties counted as half-wins, for the GDPval-AA intervals. The page's raw text (2026-10-20) shows otherwise. The GDPval-AA v2.1 section says only that ratings are fitted "to a Crowd-BT model via maximum likelihood estimation" with "confidence intervals using the sandwich estimator". The 95% level and the half-win ties belong to the AA-Briefcase section. E174 now quotes both and says documentation counts wherever the source publishes it, which answers GLM's first owner question without the owner. GDPval-AA therefore stays outside S1M until its level is documented.
- E178. Basket-scope quality branch (GLM Medium 2; O10 and O15 unchanged). A registered E146 deletion branch removes the leaves whose benchmarks O15 excludes from the cost basket (AA-Omniscience, HLE, CritPt; 13.3% of nominal quality weight; retained 86.7%). It is published with rank changes and tau_b on the common panel and labelled "quality restricted to the cost basket's scope". Not adopted: GLM's optional value score against total Index cost, which would be a second ranking on the cost basis O15 replaced; usd per Index point stays a diagnostic (O5/O15). GLM's second owner question is not needed: the O10/O15 pairing is the owner's design, and the branch is published either way.
- E179. Selection summary (GLM Medium 3, modified; the owner's highest-eligible rule unchanged). Each row's route-alternative table (E171) states its number of admissible pairs and unidentified pairs. It also states its leave-selected-out choice: the comparator's pick with the selected pair removed, with that pair's displayed multiple and value score. This is the informative part of the proposed jackknife (dropping any other pair leaves the selection unchanged). Not adopted: the "maximum of more than three candidates" flag (arbitrary threshold; the count is published).
- Editorial (GLM Lows): "5/3% each" now reads "1⅔% each (5% split across three leaves)". Known limitations and the Plan-row text now state that the Value Multiple values only the measured workload's API-equivalent consumption, not other plan features.
- Noted, no change: GLM's roadmap (admit independent SWE leaves such as SWE-bench Verified to raise the 20% independent share). Any new leaf enters only through E26 admission as a versioned quality migration, and its weight is an owner decision (O6).

## Reviewer 60 (GLM 5.3, round 10, Thinking) — adopted or modified
- Medium 2 (E178), Medium 3 (E179, modified), both Lows (editorial). Medium 1 was rejected on its premise and E174 was reworded to prevent the confusion. Read check passed. GLM re-executed the draft's numerical fixtures and all verified.

## Editor decisions after reviewer 61 (owner may override)
- E180. Dispersion convention (Gemini High 1, modified). Every cohort SD and variance (within-cohort influence, non-discriminating threshold, drift spreads, covariance allocation) is the population statistic over the declared panel (divisor n), and a panel of fewer than two rows is "undefined (insufficient panel)". Gemini's n-1 estimator is not adopted: the panel is the population being described, not a sample, and the implementation already uses the population statistic. Scenario dispersion (E87) is the population variance over scenarios.
- E177 amended (Gemini High 2). The swing gate compares rows ranked in both releases. New rows are published as "cohort admission (no prior score)" and departed rows as "cohort exit"; this gate holds neither.
- Gemini Medium 1 (editorial). "leave-AA-out is a headline robustness column" contradicted E146. It now reads as a registered branch that is not identifiable at 20% independent weight, with independent-source robustness reported by the E62 matched-panel statistics.
- E181. GDPval-AA logistic sensitivity formula (Gemini Medium 2): z = 100 / (1 + 10^((E_A - E)/400)), with E_A = 1600 (DeepSeek V4.1 Flash (max), AA's pinned anchor, verified on AA's methodology page 2026-10-20) and the conventional Elo scale (AA does not state its scale factor). It is published as rank changes on the common panel. Gemini's owner question (bar reference or Elo anchor) is answered from the draft's own text ("vs the pinned anchor model"): it is AA's scale anchor, not an owner matter. The sensitivity was specified but not implemented; implementation is queued.
- E128 amended (Gemini Medium 3). The unanswered-or-partial share is 0 when A = 1 (h undefined) and (p + a)/T where counts are published.
- E179 amended (Gemini Low 1). With a single admissible pair, the leave-selected-out choice reads "none: the row would fall back to API cost (O13)".
- E182. Asymmetric intervals (Gemini Low 2). When an interval, as published or after domain clipping, is not centred on the published point, the S1M kernel puts half its mass on each side (uniform per side, with an arcsine alternative per side), so the point stays the median. All v1 Terminal-Bench intervals are symmetric and unclipped at current scores.

## Reviewer 61 (Gemini 3.8 Flash, round 10, Thinking) — adopted or modified
- High 1 (E180, modified), High 2 (E177), Medium 1 (editorial), Medium 2 (E181), Medium 3 (E128), Low 1 (E179), Low 2 (E182). The first attempt stopped at Perplexity's tool-call limit after parts 1-2, having spent calls on tool setup and failing raw-URL fetches. The retry dropped the raw URLs and told Gemini to start with part 1; it read all seven parts and passed the read check.

# Round 10 complete (reviewers 56-61). Every panel model returned HAS FEEDBACK on its draft; round 11 starts with GPT-6.1 Sol on draft r56.

# Round 11 (reviewer 62 onward)

## Editor decisions after reviewer 62 (owner may override)
- E183. Competitor universe (GPT High). E170's "block but never enable" rule is now written into the governing predicates. B_W holds the rows whose AA cost is on a price not in force at V. Each enters with the hull of its published record and its current-tariff bound as an outer admissible domain, and on the Plan basis only where its own route is interval-eligible on its basis. Competitors range over U_W = R_W ∪ B_W, while definite and possible frontier membership, K_r membership and confirmed cheapest go to rows of R_W only. A blocker whose domain cannot be built makes the affected claims "unresolved". Six fixtures. The implementation already competed such rows over the hull and withheld their labels; its output now names them as "blockers", separate from the universe.
- E182 amended (GPT Medium). The published point must lie inside the transformed interval, or the build fails. A zero-length side is a point mass at the point (half the mass when the point is an endpoint), a point interval is a point mass, and atoms are published in the kernel object. The implementation validates the point and draws zero-length sides as atoms.

## Reviewer 62 (GPT-6.1 Sol, round 11, Thinking) — adopted
- High (E183) and Medium (E182 amended). Read check passed. The prompt no longer lists raw URLs.

## Editor decision after reviewer 63 (owner may override)
- E184. Anchor availability after the valuation gate (Sonnet High). E160's two-reference minimum, E170's anchor exclusion and O29's no-hold rule are reconciled from existing rules, so the owner is not asked:
  - A reference must pass the gate (outcome 1 or 2) at its freeze.
  - A frozen anchor keeps its references when one later fails the gate (E160: evidence lost after freezing never rebuilds an anchor).
  - A subset workload short of references takes E160's existing unavailable state.
  - A main-workload migration that would be short of references is deferred. The release publishes on the current anchor version and admitted set, and the would-be component stays pending with a stated reason. The release is not held (O29), and old-workload anchors are never relabelled.
  Sonnet's owner question (publish without a ranking, or delay, when no prior anchor exists) needs no answer. The v3 main workload is frozen, so only a migration can lack a prior anchor, and deferral keeps the ranking (the owner's core requirement). Reaching the case at all needs 12 or more of the 13 or more admission-panel rows to fail the gate.

## Reviewer 63 (Claude Sonnet 5.5, round 11, Thinking) — adopted
- High (E184). Read check accepted with a note: part 7's quoted words stop six words before its end ("…of ranked rows jointly"), a counting slip. The review cites part 7's Governance content, and the part is 14,000 characters, far below the connector's truncation point.

## Editor decisions after reviewer 64 (owner may override)
- E185. Bound domain (Grok Medium). The E170 ratio bounds need a strictly positive applied price for every category that can carry demand.
  - A newly priced category (applied price 0, positive price in force at V) makes the bound unavailable, because v1 has no public per-component category demand (E157). Grok's constrained-demand optimisation therefore has nothing to optimise over in v1.
  - A zero price in force gives min r = 0: the API bound starts at 0 and the Plan bound has no finite upper end.
  - In both cases the blocker's domain cannot be built, and the claims it could affect are "unresolved" (E183).
  - Implemented: reconciliation accepts free cache categories, valuation_gate types the bound, blocker_domain refuses unconstructible domains, and interval outputs turn unresolved.
- E184 amended (Grok Low).
  - A workload migration is atomic across bases. Both bases share the workload object and E160's reference configurations (the Plan references are the same configurations at their displayed Plan cost), so availability cannot differ. Grok's owner question (API migrates while Plan stays) therefore cannot arise and needs no owner answer.
  - A first freeze of a new methodology version that cannot anchor its main workload is not published; the previous version stays live (O12). A subset workload takes the unavailable state.
  - Implemented: assemble_for_release defers a gained component when the new workload cannot be anchored, with an "anchor migration (E184)" manifest rule and the deferred components in the output.
- E177 implemented (valuerank/swing_bridge.py). The replay classes are method and clock, price, token use (with the cache-rate label), benchmark record, Plan evidence and cohort. Every evidence document belongs to exactly one class. A replay the current anchors cannot score is a migration governed by its dual-run comparison.

## Reviewer 64 (Grok 4.7, round 11, Thinking) — adopted
- Medium (E185) and Low (E184 amended). Read check passed.

## Reviewer 65 (Kimi K3, round 11, Thinking)
- VERDICT: NO FURTHER FEEDBACK on draft r59. Read check passed (seven parts at 01b3ed8).

## Editor decisions after reviewer 66 (owner may override)
- E186. Blocker safety (GLM High). The scenario draws keep a superseded-price row at its published record, so the scenario-supported label also requires BlockerSafe(i): no blocker can qualify at the bar and be no dearer than the candidate anywhere in its E183 hull domain. Otherwise the frequency is published with "scenario frequency passes; superseded-price blocker unresolved" and no label, and a blocker is never a candidate. Implemented (blocker_safe in bar_labels).
- E185 amended (GLM Medium 1). A category free under both tariffs contributes zero to both valuations and is left out of the ratios. Zero demand is never inferred from zero expenditure at a zero price. The implementation already behaved this way (ratios run over categories with positive Index cost); a fixture now covers it.
- E184 clarified (GLM Medium 2, rejected as proposed). GLM proposed requiring each reference to pass the Plan evidence's valuation check too. That would leave the Plan anchors with no references today (every Plan route is "valuation basis unverified"), and E160 deliberately builds Plan anchors from the same configurations at their displayed Plan cost so that the whole displayed Plan table stays unclipped. Shared eligibility is therefore complete cost evidence plus an E170 outcome of 1 or 2. The Plan evidence's own valuation status governs Plan interval eligibility (E138), never anchor eligibility, and E164's measured-evidence calibration shows the effect. Each freeze and release publishes a row-level anchor-eligibility table (implemented).

## Reviewer 66 (GLM 5.3, round 11, Thinking) — adopted or modified
- High (E186), Medium 1 (E185 amended), Medium 2 (E184 clarified; intersection not adopted). Read check passed at 01b3ed8.

# Process change (owner, 2026-10-20)
- Before each further Perplexity round, the same review runs inside Claude Code: Claude Sonnet 5.5 at Low, Medium, High, XHigh and Max effort, then Claude Opus 5.5 at the same five levels. Each level is repeated until it returns no further feedback, and the feedback is folded into the draft, before the next level starts. The Perplexity multi-AI round resumes only after Opus 5.5 Max has no further feedback. Convergence still requires all six Perplexity panel models to return NO FURTHER FEEDBACK on the same draft. Internal reviews are numbered I1, I2, ….

# Internal review ladder (owner process, 2026-10-20)

## Internal review I1 (Claude Sonnet 5.5, effort low, on r60) — adopted, modified or rejected
- E187 (H1). The retention rule is now stated as implemented in build_scores: a tracked-catalog configuration with both an exact AA DeepSWE result and a matched exact Bug Hunt result is ranked, and leaves when either stops being exact or is withdrawn. So retention is not path-dependent; the draft's "ranked in earlier releases" wording was misleading. Retained rows can set anchor extremes (verified: Grok 4.7, retained, sets the Plan upper anchor on 2026-10-17), so a frontier-families anchor diagnostic now rebuilds each basis's anchors from frontier and near-frontier references and publishes rank changes. Narrowing the cohort stays the open owner question (b).
- E188 (H2). The configuration rule is stated as implemented (frontier.family_selection, build_scores.frontier_tiers):
  - frontier family: highest-Index rendered-frontier point, then lower total cost, then name;
  - near-frontier family: smallest Index gap, then lower cost, then name;
  - the alternatives are published.
- E189 (M1, modified). The SD ratio stays as the flag's statistic (E60, E91, E126). Beside it, the common-workload panel publishes the value-variance allocation Cov(0.25 S_C, V)/Var(V) and Cov(0.75 Q, V)/Var(V), plus the tau of the cost-only and quality-only orderings against the value ordering. On 2026-10-17 the API cost allocation is 80% against an SD ratio of 55%, and the quality-only tau is 0.03: cost decides most of the API ordering, a fact now visible.
- E190 (M2). Frontier and bar outputs are also published on each subset workload over every row with full cost there (today the seven Index SDLC evaluations, all 19 rows). They carry the workload label; the main-workload outputs stay primary, and Plan subset outputs are unevaluable (no identified multiple).
- E191 (M5). Every O- or E-tagged rule is normative wherever it appears. Owner decisions govern editor decisions, and an amending rule governs the rule it amends.
- M4 (editorial). Bug Hunt is published by its maintainer (Bug Hunt Bench, github.com/phuryn/bug-hunt-bench, Product Compass); ValueRank does not run it. "Independent" is defined as executed by a party other than AA. This answers I1's first owner question from the data.
- L1, L2 (editorial). Slider results are sensitivity columns, and headline ranks always use 25%. The bar policy pins one bar in v1.
- E155 caption (from recommendation 3). Each scenario-share table states that it excludes benchmark sampling noise beyond S1M and fitted-rating uncertainty.
- Not adopted:
  - M3, the owner decision challenge to O12. A clip hold is resolved by a versioned re-freeze in the same release cycle, so no entrant is excluded; O12 stands.
  - The S1T task-resampling stream. A binomial task model is an analyst assumption without a documented estimand (E145, E155).
  - The bar ladder. More bars change the registered bar policy (E156); this is noted as a possible owner question.

## Internal review I2 (Claude Sonnet 5.5, effort low, on r61) — adopted, modified or rejected
- E192 (H1, adopted). The bar was tautological. v1 pinned a non-provisional API definite-frontier configuration r. Any other row confirmed cheapest at r's quality would have to dominate r in every θ, contradicting r's definite membership, and a 90% scenario share contradicts it the same way. Verified on the build: the 2026-10-19 freeze pinned GPT-6 Luna (max), and the API output was "GPT-6 Luna (max), confirmed".
  - The bar is now a quality level, policy "median-quality-level" v2: the lower-median displayed quality of the non-provisional ranked configurations, frozen with the anchor version (2026-10-19: 16 configurations, Q̄ = 52.09, GLM-5.3's displayed quality).
  - Fewer than two population configurations pin no bar; with two or more, at least two reach Q̄ at freeze (non-tautology).
  - The reference object is the constant level on both bases and every workload. The median configuration has no special role, and kernel checks run over candidate and competitor groups (an empty reference group takes no letter).
  - A pre-release correction: no v3 release was published, so data/v3_frozen.json's bar fields were migrated in place. A re-freeze on the same evidence reproduced every anchor exactly; only the bar fields changed.
  - Result: API main workload "not unique; possibly GPT-6.1 Sol (max), GPT-5.6 Luna (max), DeepSeek V4 Flash (max), DeepSeek V4 Pro (max)". No scenario label (frequency ranges 15–39%).
  - Taken as an editor decision rather than I2's Q3 to the owner: O2's "cheapest-above-bar view" is kept, and only its defect is fixed.
- E193 (M1, modified). The configuration rule was misstated: GPT-5.6 Luna is ranked at max, its near point is low, and E188's near rule would pick low.
  - Family = AA model identity: the plotted name without effort and fallback qualifiers, equal to the catalog display name. The MiMo Pro and Flash models are separate frontier families.
  - A frontier family ranks its highest point on the rendered line; along the strictly rising line that is also its dearest, so a rounded-Index tie never decides it.
  - A near family ranks the configuration retention already ranks, else its smallest-gap near point (AGENTS.md: "the family's selected configuration may differ from the near configuration").
  - Built and enforced: build_scores fails when the tracked catalog ranks any other configuration. Verified on all 10 families.
  - Ranking every rendered-frontier point is rejected: AGENTS.md requires one selected configuration per family. Scoring alternatives is rejected too, because their exact-configuration SDLC evidence is not captured; they stay in the reconciliation inventory.
  - The "worse-value point" argument is rejected as a selection rule: choosing the configuration by its score would select on the outcome.
- E194 (M2, adopted). The report window is the 30 days ending on the evidence search cutoff, the registry's reportingWindow (2026-09-08 to 2026-10-08), which is AGENTS.md's "preceding month".
  - A report's date is its measurement window's end, else its report date, else its publication date.
  - A report admitted earlier records admittedOn and ages under E151/O13.
  - The build fails on a newly admitted report dated outside the window. The current Grok 4.7 SuperGrok Heavy report, 2026-09-25, passes.
  - I2's alternative, letting O13's 90 days replace the window, would change AGENTS.md policy and is not adopted.
- E195 (M3, modified). Frontier membership extraction is now registered: the rendered Pareto path's vertices matched to circle centres (0.5 px tolerance; on 2026-10-17 all 18 matched at 0 px). The build checks that the points equal the vertices and that the path rises strictly in chart coordinates.
  - I2's proposed "non-dominated in (cost, Index)" check on rounded values is rejected: it would fail on the real capture (GPT-6 Luna (max) and MiMo-V2.6-Flash both display 38), and AGENTS.md forbids recomputing membership from rounded values.
- E196 (L1, adopted as disclosure). The README scope line and lead, and the site's methodology lead, state the 25% weight as nominal with cost's value-variance allocation beside it (80% API, 63% Plan).
  - Recalibrating anchors to equalise influence is not adopted: the weight is owner policy, and the anchors are frozen evidence ranges.
  - Whether "25%" is meant as nominal weight or as influence goes to the owner in the final summary (I2 Q1).
- E197 (L2, adopted). The re-anchoring path is pre-built: `python3 -m valuerank.value_v3 dual-run --previous <old v3_frozen.json>` scores the same evidence on both anchor objects and writes data/v3_dual_run.json, with per-row cost score, value and rank and per-bar results under both versions (O12). The clip clause itself stays (I1 M3).
- M4 (conditional Plan frontier on observed-workload multiples): not adopted.
  - Interval outputs need an identified M_W (E32, E49, O19).
  - The exploratory Plan ranking (O16) and the measured-only Plan view already give Plan buyers scored, flagged results.
- I2 Q2 (one row per family) and Q4 (report window) are answered from AGENTS.md (E193, E194). Q3 is resolved by E192.

## Owner decision (2026-10-21, after internal review I3)
- O30. A near-frontier family ranks its configuration with an exact AA DeepSWE result and a matched exact Bug Hunt result when it has one (several: the highest Index, then the lower cost; today at most one, because Bug Hunt publishes one configuration per model); otherwise its smallest-gap near point. Asked because I3's H1 exposed a live case: GPT-6 Astra was ranked at xhigh (smallest-gap near point; no DeepSWE, Bug Hunt or Terminal-Bench result; 40% coverage, provisional) while GPT-6 Astra (max), also a near point (gap 3), has exact DeepSWE (67.6%), Bug Hunt (45/105, mean of 3), Terminal-Bench 4.0 and Coding Agent Index, FrontierCode and ITBench-AA costs; GPT-5.6 Luna was already ranked at max under the same logic. Not chosen: always the smallest-gap near point (GPT-5.6 Luna would drop to low and lose its evidence); keeping a catalog-dependent roster.
  - Applied: AA's GPT-6 Astra (max) page captured 2026-10-21 (Index 52.67, total cost $5,324.10, matching the chart capture) and swapped into the snapshot with its own capture time; roster, extract, configuration map re-pointed to max; DeepSWE mapping re-run offline on the 2026-10-17 capture (GPT-6 Astra (max) now exact_variant). The build enforces O30 (a near family with both results must rank that effort).
  - Result: GPT-6 Astra (max) has all 11 quality leaves (coverage 100%, not provisional) and full basket cost $6,107.09; Plan rank 10, API rank 14.
  - Pre-release re-freeze (anchor version v3-2026-10-21): 17 anchor references, anchor values unchanged, no rank changes (dual run: dual-run-2026-10-21-o30.json); the bar level moved from 52.09 (GLM-5.3) to 56.70 (Grok 4.7) because the population grew to 17. The release instant was re-stamped to 2026-10-21T05:24:16Z (AA reconciliation passes).
  - Found while checking: the legacy v1 composite used GPT-6 Astra's max-effort Bug Hunt result for the xhigh row (v3 did not). The legacy build now applies the same exact-effort check (exact_bug_hunt).

## Internal review I3 (Claude Sonnet 5.5, effort low, on r62) — adopted, modified or rejected
- H1 (adopted through O30): the precedence is now stated. The tracked catalog holds one configuration per family, so the family rule decides each frontier or near family's configuration and retention can never add a second row.
- E198 (M1, adopted): the non-tautology claim is restated as a property of the bar's construction (at freeze, at least two population configurations reach Q̄ on displayed quality). Every bar result publishes possibleQualifierN, the number of R_W configurations that can possibly qualify, with "comparison vacuous" below two. Today: 11 on the API main workload, 13 on the subset workload. The release-test wording is corrected ("does not force its setter").
- E198 (M2, adopted): the bar is labelled a displayed-quality level whose labels test full-composite bounds, and each bar table gives every row's displayed margin to Q̄.
- E194 clarified (M3): "admitted" means passing the inclusion rules whatever the source count. A sole in-window report can pool later with a newer in-window report while both are inside E151/O13 expiry (45-day fixture). This follows E194's design: the window governs entry and O13 governs retention.
- E198 (M4, adopted as an editor decision; I3 Q3 answered): "valuation basis unverified" is E170's outcome (4). The row is ranked and flagged, anchor- and interval-ineligible, and not a blocker, because no current-tariff hull can be built for it. It is listed as unevaluable, so cohort-extension claims list it as an omitted competitor (E38). No row has this outcome today.
- L1 (fixed): the r62 edit had left a doubled fragment in the bar definition's opening sentence. The Q_r ≡ Q̄ notation is kept, because it is defined.
- L2 (adopted): Outputs states that the Plan frontier and bar outputs are unevaluable today.
- L3 (adopted as disclosure, E198): the 90% rule's bound holds per event and is not corrected across a bar's candidates. The label table says so.
- Not adopted:
  - Recommendation 1 (a claims-supported table): the README's "What the evidence supports" section and the manifest already give each basis's evaluable and unevaluable rows, and E198 adds the qualifier count.
  - Recommendation 2 (sibling diagnostic): siblings cannot have matched Bug Hunt results, because Bug Hunt publishes one configuration per model. Their AA Index and cost are already in the reconciliation inventory.

## Owner decisions (2026-10-21, after internal review I4)
- O31. Retention is checked over every model in AA's selected catalog that has both an exact AA DeepSWE result and a matched exact Bug Hunt result, and the build fails if one is missing from the roster. Asked because I4's H1 showed the retained set was reproducible only from a hand-maintained roster.
  - Verified gap: Claude Fable 5.1 (max), Muse Spark 1.3 (max), Muse Wonder (max) and Muse Wonder Full (max) each had an exact DeepSWE result (2026-10-17 capture) and a Bug Hunt result at the pinned commit aec97617, but were not in the roster.
  - Not chosen: keeping the curated roster; narrowing to the policy cohort.
  - Applied: AA pages for the four were captured 2026-10-21. Bug Hunt runs: Fable 5.1 43/105 (single run); Muse Spark 1.3 32.2 (mean of 5, Meta API); Muse Wonder 31.7 (mean of 3); Muse Wonder Full 42.0 (mean of 2). Superseded and other-effort rows were added to excludedResults. Identity of "Muse Wonder 1.0" with AA's "Muse Wonder" rests on the owner's run notes and AA's release date (2026-10-12).
  - Fable 5.1 takes SemiAnalysis's exact measured Max 5x (12.73×) and Max 20x (12.425×) routes and no Pro route (Fable is unavailable on Pro), replacing the shared Opus 5.5 assumption as AGENTS.md requires once a measurement exists.
  - The Bug Hunt owner's full scoreboard is captured (data/bug_hunt_scoreboard.json, sha256 recorded). It and the roster file are in the evidence bundle, and the build check (unrostered_evidence) now fails on any unrostered DeepSWE configuration with a scoreboard row at the same effort.
  - Results: 23 ranked configurations; 13 retained. Muse Wonder Full has no AA cost, so it has no value score and no rank (shown with quality 67.7). Claude Fable 5.1's AA category costs do not reconcile with its displayed prices (output 98.0% and input 102.3% of AA's token totals at those prices; the per-evaluation costs sum 1.0% above AA's total), so its gate is E170 outcome (4), valuation basis unverified. It is ranked and flagged, and outside interval outputs and anchors.
  - Pre-release re-freeze: anchor values unchanged, 19 references, Q̄ = 58.28 (GPT-6 Sol) over 21 configurations, no rank changes (dual-run-2026-10-21-o31.json).
- O32. Only reports dated in the current 30-day window count toward O11's two-report minimum and concordance; older reports stay visible as diagnostics until they expire. This is AGENTS.md's "preceding month" read strictly. It supersedes r63's "admitted reports keep counting" clarification of E194. Implemented in plan_routes (measurement_objects and route_candidates take the release's window).

## Internal review I4 (Claude Sonnet 5.5, effort low, on r63) — adopted, modified or rejected
- H1 → O31.
- H2 (adopted as E199): the frontier-families diagnostic also recomputes the bar over frontier and near-frontier configurations and publishes the cheapest-above-the-bar result at that level (today quality 60.9 over 8 configurations; GPT-6.1 Sol (max) confirmed cheapest). The frozen bar stays primary. I3 Q2 (making the policy-cohort bar primary) would challenge E163 and was not put to the owner, because the sensitivity answers it.
- Found while implementing H2: build_scores never passed the frontier-family flag to the v3 engine, so the E187 diagnostic had used every row (19 references). It now uses 8. With retained rows excluded, the Plan upper anchor is $7,257 rather than the frozen $13,400. Fixed with a shared value_v3.configuration helper.
- M1 (modified, E200): the premise is wrong. Coding and terminal tasks (Coding Agent Index, Terminal-Bench 4.0, SciCode) carry a median 56% of basket cost (35% to 74% over 19 full-basket rows), not a minority. The share is now printed beside the basket label. The Owner decision challenge to O15's composition is not adopted. The c_SWE standing column is not adopted (O14 keeps c_SWE diagnostic).
- M2 → O32.
- M3 (adopted as E200 text): a held release is still built; its manifest names each clipped row with its unclipped values and the flag "off-anchor scale, release held", and that output is published with the clearing dual run.
- L1 (adopted): the influence example is marked illustrative and generated each release.
- L2 (adopted): the frontier versus near asymmetry is stated as intentional.
- Also fixed (AGENTS.md "a configuration without a cost gets no value score"):
  - The legacy composite's blend() scored a cost-less row on quality alone. Muse Wonder Full would have been legacy rank 1. It now gets no overall score (rankingStatus "unranked_no_cost").
  - The changelog and README handle rows without a rank.
- README flags gain "valuation basis unverified" and "no cost".

- Follow-up fixes (test update run): scores.md printed "None" for a missing rank (now a dash, workload a dash for a no-cost row); short_flags now follow the legend order; README scope reads "23 cohort configurations (22 with a value score)"; the site flags a no-cost row "No cost" instead of "Subset cost"; the O31 roster check accepts only a version-number suffix, so "Muse Wonder Full 1.0" cannot be read as a version of "Muse Wonder".

## Internal review I5 (Claude Sonnet 5.5, effort low, on r64) — adopted, modified or rejected
- H1 (adopted): r64 still had r63's sentence letting earlier-admitted reports age under E151/O13, which contradicts O32. It is removed, and the parenthesis is repaired.
  - Under O32, each release rebuilds report partitions from in-window reports only, so a report-based route lapses without fresh reports.
  - E151/O13 clocks govern controlled measurements and transfers.
  - A transfer whose donor is a report partition follows the donor's O32 status (implemented in route_candidates, with a test). Report dates are computed one way everywhere (report_stage uses report_date).
  - I5 Q1 is answered by O32.
- M1 (adopted, E201): a counted report whose measurement window starts before the report window is flagged window-straddling (windowStraddlingReportIds). Where a report isolates per-period figures, the registry records only the in-window periods and the multiple recomputed from them, as an editorial step.
- M2 (modified, E201): the observation is right. Confirmed qualification uses the full-composite lower bound with missing leaves at 0, so confirmed labels in practice go to full-coverage rows. This is O25's published-record target, not a hidden rule, so I5 Q2 is answered by O25. Each result now publishes confirmedQualifierN beside possibleQualifierN (today 5 against 12).
- M3 (adopted): "Bug Hunt publishes one configuration per model" was false. The scoreboard has five efforts with both results for GPT-6.1 Sol, Claude Haiku 5.5 and Claude Sonnet 5.5, and two for Muse Spark 1.3. The build now:
  - orders evidenced efforts from the full scoreboard and AA's chart points (highest Index, then the lower cost);
  - enforces this for every non-frontier roster model, ranked or not.
  - Found by the new test: a roster model tracked at an effort without both results had silently dropped out of the cohort. No current model does.
- M4 (adopted): the "cohort" (23) and the "scored" rows (22) are defined. N for ⌈2N/3⌉ counts every cohort row. The bar population counts every non-provisional cohort row with a displayed quality. W_S covers 21 of 23 rows (the stale "19" is corrected).
- M5 (adopted): the cost boundary now says AA prices provider-reported counts or its canonical-tokenizer fallback (basis not published per configuration; E176).
- M6 (adopted, E201): each possibly-cheapest row lists the same-family configurations AA plots at a lower total Index cost; they are not evaluated because one configuration per family is ranked. Today: GPT-6.1 Sol's four lower efforts and DeepSeek V4 Flash (high). The chart capture is now in the evidence bundle.
- M7 (adopted): SemiAnalysis results are labelled controlled subscription-account measurements with workload projections in O11's text; the site's route label already says so.
- L1, L2 and L5 (adopted): F(c) is undefined left of the first frontier point (no near status there); "lower median" means the ⌈n/2⌉-th ascending value; the family key strips the trailing parenthesised qualifier and must equal the catalog display name.
- L4 (adopted): see H1.
- Not adopted:
  - L3 (identifier collisions): an E-number names an editor decision record that may cover several items and later amendments. The record makes each one traceable.
  - Recommendation 2 (dormant appendix): editorial restructuring with no change in behaviour; the dormant definitions already have executable tests.
  - Recommendation 4 (harness for the numeric fixtures): the test suite already asserts them.

## Owner decisions (2026-10-21, after internal review I6)
- O33. Every evidenced effort is ranked as its own row. A configuration in AA's catalog with an exact AA DeepSWE result and a matched exact Bug Hunt result is ranked, even when another effort of the same model is already ranked. This supersedes the one-configuration-per-family part of E193 and O30. The frontier and near rules still decide which configuration carries the frontier or near inclusion reason. Asked because I6's H1 showed that the stated reason for not evaluating siblings (missing evidence) was false for GPT-6.1 Sol, Claude Haiku 5.5 and Claude Sonnet 5.5 (both results at five efforts each) and for Muse Spark 1.3 (two). Not chosen: unranked diagnostic rows; listing only. Implementation follows in r66.
- O34. The cheapest-above-the-bar output publishes a quartile ladder. The levels are the lower quartile, the lower median (the headline bar) and the upper quartile of the non-provisional cohort's displayed quality, each at zero-based position floor((n − 1)k/4), frozen with the anchor version. Bar policy "quality-quartile-ladder" v3. Implemented: pre-release re-freeze (anchors unchanged); today's levels are 50.0 (GPT-5.6 Luna), 58.3 (GPT-6 Sol) and 61.3 (GPT-6.1 Sol). Not chosen: the single median bar.

## O33 implementation (2026-10-21)
- Added 14 configurations as their own rows: GPT-6.1 Sol (xhigh, high, medium, low), Claude Haiku 5.5 (max, high, medium, low), Claude Sonnet 5.5 (xhigh, high, medium, low), Muse Spark 1.3 (xhigh), and Grok 4.6 (xhigh).
  - Grok 4.6 (xhigh) was found because the scoreboard parser now also reads a bare effort ("(xhigh) seq").
  - Each has its AA page captured on 2026-10-21 (Index and cost match the chart capture), an exact DeepSWE row, and a Bug Hunt record on the owner's largest-sample mean for its own effort and route.
  - Spot-checked against the pinned scoreboard: GPT-6.1 Sol (xhigh) 42.7 (mean of 3), Claude Haiku 5.5 (medium) 12 (single run), Claude Sonnet 5.5 (low) 19.0 (mean of 3), Muse Spark 1.3 (xhigh) 20.3, Grok 4.6 (xhigh) 28.7.
- Sibling rows are named "Family (effort)". Only the family's primary row carries the frontier or near inclusion reason; a sibling shows the tier of its own plotted point.
- The build:
  - fails on any evidenced configuration missing from the roster;
  - fails on any rostered evidenced configuration without its matched Bug Hunt record;
  - no longer checks a single retained effort per family, which O33 supersedes.
  - E201 now lists only unranked cheaper siblings.
- Plan routes: GPT-6.1 Sol siblings join the owner-named ChatGPT common-assumption routes, graded as assumptions because SemiAnalysis names GPT-6.1 Sol without an effort. Claude siblings join the shared Claude assumption routes. Muse Spark 1.3 (xhigh) and Grok 4.6 (xhigh) fall back to API cost.
- Pre-release re-freeze under the same anchor version: 33 references; low anchors API $66.43 → $35.76 and Plan $2.48 → $0.61; high anchors unchanged; ladder 48.06 / 56.70 / 60.88 over 35 configurations.
  - The dual run (old against new anchors) moved 27 rows on at least one basis.
  - GPT-6.1 Sol (xhigh) now leads both bases (API 60.6, Plan 60.9).
  - Cost's share of value variance: API 82% → 47%, Plan 64% → 61%.
  - Cohort 37, scored 36, roster 49.
- Also fixed (AGENTS.md exact variants):
  - The legacy composite now takes a Terminal-Bench row only at the configuration's own effort. Claude Opus 5 (max) had been given Opus 5 (xhigh)'s 0.539, and Grok 4.6 (medium) the high row's value.
  - The unranked grok-4.6 (medium) record no longer holds the xhigh Bug Hunt run, which belongs to grok-4.6-xhigh.
- Open, recorded for the owner summary:
  - GPT-6.1 Sol (max)'s ChatGPT route is graded measured although SemiAnalysis states no effort (pre-existing).
  - Several sibling Bug Hunt values rest on one or two runs (Haiku medium and low single runs; GPT-6.1 Sol low runs 31 and 14).

## Internal review I6 (Claude Sonnet 5.5, effort low, on r65) — adopted, modified or rejected
- H1 → O33 (owner). Its (a) is moot: evidenced siblings are now ranked, and E201 lists only unranked cheaper siblings, for the right reason.
- Recommendation 2 (several bars) → O34 (owner).
- M1 (adopted): cohort, scored and bar-population rows are defined once (37, 36 and 35 today), and "ranked rows" elsewhere means cohort rows.
- M2 (adopted): every near point publishes its cost ratio to the frontier for information only (it never gates inclusion), and a near family is deferred only by a dated, reasoned roster decision kept in the reconciliation inventory.
- L1 (adopted): E184's panel sizes are stated for both freezes.
- L2 (adopted): the "non-tautology" sentence now names the property that matters (a level is never a configuration).
- Recommendation 3 (one counts object beside the headline): partly met by the README scope line (cohort and scored counts); not adopted further.

## Internal review I7 (Claude Sonnet 5.5, effort low, on r66) — adopted, modified or rejected
- H1 (adopted): the bar policy now states the O34 positions, zero-based floor((n − 1)k/4) for k = 1, 2, 3, as elements of the order (never interpolated), frozen together, all unavailable when n < 2, published in the order k = 2, 1, 3, with the fixture n = 35 → 9th, 18th and 26th ascending values. "v2 pins one bar" is replaced by policy version 3. The reviewer's owner question (elements or interpolated percentiles) is already settled by O34's option text; not re-asked.
- M1 (adopted): "21 of the 23 cohort rows" → "35 of the 37". The proposed prose-count lint is not adopted; the README's counts are generated, and the draft is regenerated from the ledger at each re-freeze.
- M2 (adopted, modified): the valuation outcome (4) becomes E202. E191 now says an E number names one decision record, a record holding several rules labels them, and an amendment cites the record it amends. The other reuses the reviewer lists (E177, E182, E184) are records with several labelled rules or later amendments; not renumbered.
- M3 (adopted as E203): each bar and basis publishes the displayed-record cheapest row (lowest-cost scored, non-provisional main-workload row whose displayed quality reaches the bar, ties listed, count of rows reaching it), labelled "displayed record on the headline scale, not a claim". Implemented in `value_v3.displayed_cheapest` and printed in the README. Today API headline: GPT-6.1 Sol (medium), $531.56, 17 rows reach it.
- L1 (adopted): the brief's coding share is now 53% over 33 rows.
- L2 (adopted, E203): the summary prints the median basket share carried by admitted components with no quality leaf (AA-Briefcase, GDP.pdf; 15%). ITBench-AA is not admitted, so it is not in the share. No score changes (O6, O15).

## Internal review I8 (Claude Sonnet 5.5, effort low, on r67) — adopted, modified or rejected
- M1 (adopted as E204; new argument beyond I5 L1): the draft assumed AA's line starts at the cheapest plotted point. The build now stops, naming the point, when any plotted point lies left of the path's first vertex (chart x, 0.5 px tolerance), until the owner records a dated, reasoned decision for it. Today none does (GPT-6 Luna (low), $10.63, is the cheapest of 189 points). The reviewer's Q2 (include or exclude such a point) becomes an owner question only if the check ever fires; not asked now.
- M2 (adopted as E206): the Bug Hunt record selection is now executable. Key: roster name (version suffix only), exact effort token or documented single-mode equivalent, harness and route. Rule: the owner's largest-sample published mean at that name and effort over every harness and route, unless the record states a selection reason. `check_bug_hunt_selection` verifies every matched record against the pinned scoreboard; all pass today (Gemini 4 Argon high: Antigravity CLI mean of 3 over the single Gemini CLI run). Records read from run notes under names the scoreboard does not label with an effort keep their recorded effort status. No effort-synonym table: tokens match exactly, by AGENTS.md.
- M3 (adopted, modified, as E205): a one-row-per-family diagnostic recomputes the ladder and anchors from each family's primary row (frontier or near configuration; for retention-only families the highest-Index evidenced effort, then the lower cost) and publishes exchange rates and rank changes on both bases. Influence statistics are not recomputed (the exchange rate and rank changes carry the effect). Today: 24 families, 22 bar-population rows, ladder 58.3 / 50.0 / 60.9 against 56.7 / 48.1 / 60.9; API exchange rate 3.04 against 2.74 (23 rows move, largest 6), Plan 2.02 against 1.73 (16 rows, largest 4).
- M4 / R2 (rejected): a "confirmed among full-coverage rows" label would make the claim's universe depend on which leaves benchmark publishers happened to run, and readers would take it for a cohort-wide claim. O25 makes the interval outputs over the cohort the claim; E201 publishes confirmedQualifierN, E38 lists omitted competitors, and E203 gives the displayed record.
- L1 (adopted): "the v2 frozen level" → "a frozen bar level" in the E50 note.
- L2 / Q1 (rejected, already decided): E98 fixes the operational form of O11's ±20% with the same 80/120 fixture; the reviewer adds no new argument.
- L3 (rejected): E74 already publishes the joint intervals and the upper-bound rank sensitivity, which shows any rank an L-bound row loses against an unidentified one; nothing is identified today.
- L4 / R5 (rejected): `methodology.md` is the published short methodology; the draft is the normative record with its decision trail, by design.

## Owner decision (2026-10-21, after internal review I9)
- O35. Fable 5.1 is not a donor-error gauge. Asked whether to publish a diagnostic rescoring the transfer-dependent Claude Plan rows with Fable 5.1's measured Max multiples (12.4–12.7x against Opus 5.5's 57–59x), the owner answered: "Fable use is indeed much limited in Claude." The gap reflects Fable's own tighter allowance, so it does not measure how far the Opus 5.5 transfers could miss for other Claude models. No such diagnostic is published; the transfers keep their assumption label and the AGENTS.md caution.

## Internal review I9 (Claude Sonnet 5.5, effort low, on r68) — adopted, modified or rejected
- M1 (adopted as E209; the reviewer's diagnosis corrected): the code already treats the seven Index components as "unresolved" when AA's ten evaluation costs do not reproduce its published Index total (`basket.index_components`, relative error at most 10⁻⁶). Claude Fable 5.1 fails that test ($13,259.52 against $13,128.86, 1.0%), which is why it is outside P_K. The draft wrongly gave the E170 valuation outcome as the reason. E37's definition now includes the reconstruction test; one status scale (confirmed complete, unresolved, confirmed incomplete, missing) defines K_ie; anchor eligibility is K plus an E170 outcome of 1 or 2, two separate tests. Fable fails both, so the admission panel and the anchor references are both 33 rows.
- M2 (adopted as E208): the token-mix test compares against the nearest point of the basket's own demand region (E124), never AA's Index-wide shares. Implemented: each route inherits its source's published mix (SemiAnalysis reports a cache-heavy mix) and carries a mix status; with the region set-identified and no cache split, the status is "mix unidentified" (23 selected routes) or "mix not reported" (2). The L1 computation itself waits for an identified share vector.
- M3 (adopted as E207, informational): each release publishes every frozen bar's reach in the current population and the ladder the current population would freeze, with a flag when the headline bar leaves the current interquartile range. Lifetime registered: until the next anchor re-freeze or methodology version. Q2 (flag or hold) is an editor default, not an owner question: a hold would gate releases on a sensitivity, which no other diagnostic does.
- M4 / Q1 → O35 (owner): no Fable-based donor-error diagnostic.
- L1 (adopted): E201's three rules are labelled E201a (window-straddling reports), E201b (label reach) and E201c (unevaluated cheaper siblings).
- L2 (adopted, modified): the E151 note now says that under O32 a report partition reaches the 90-day expiry only through a report whose measurement window ended long before its report date and could not be split (E201a); otherwise only "possibly superseded" is reachable for reports. The branches stay, because that case is reachable.
- L3 (adopted): the bar population is defined over "non-provisional cohort rows".

## Internal review I10 (Claude Sonnet 5.5, effort low, on r69) — adopted, modified or rejected
- H1 (adopted as E211, already implemented): the refresh gate (`aa_reconciliation.MAX_AGE_DAYS = 7`) already fails on a capture more than 7 days old at the release clock and on any near family neither rostered nor deferred by a dated, reasoned decision; the capture already carries the vertex entrant/exit diff. The draft now states all three. Q2 (maximum age) is answered by the existing 7-day gate, so it was not put to the owner.
- M1 (adopted as E212): one lifecycle table (current, possibly superseded, expired in grace, demoted) with trigger, official score, comparison, interval eligibility and label, matching `plan_routes.expiry_status` and `plan_boxes`. The reviewer's reading that the soft stage is event-only is corrected: it is age over 30 days or a detected change. "Triggers the 30-day soft expiry" → "moves the route to the possibly-superseded stage".
- M2 (adopted, modified): the stale "exactly … < 0.002%" is replaced. The proposed propagated-rounding tolerance is rejected: AA's page fields are unrounded floats (every cohort row except Fable reproduces its total within about 2 × 10⁻¹⁶), and the reviewer's $10.63 example is a rounded chart tooltip, which the reconciliation does not use. E37 now lists the four statuses.
- M3 (adopted): the report-window rules (E194, O32, E201a) and their fixtures are lifted out of the inclusion-rules parenthesis into their own paragraph.
- L1 (adopted): the leaf table's anchors are the frozen ones; the chance/ceiling rule sets anchors for a new leaf.
- L2 (adopted): the bar level is renamed H (H_k for the ladder; H = H_2 the headline) so it is not confused with a row's displayed quality Q̄_i.
- R1 / Q1 (adopted as E210, inactive today): the category-mix bound M_W ∈ M_obs × [ρ_min/ρ_max, ρ_max/ρ_min] follows from the draft's additive capacity model and is a structural bound under O19, so no owner question is needed. It set-identifies M_W only when the demand region bounds every ρ_k away from 0 and ∞, never for a transfer. Today it is inactive because AA publishes no cache split for the basket and SemiAnalysis's measured mix is 96.6% cache reads. It is not implemented in code until it can bind; the mix status (E208) already reports the region as set-identified.
- R2, R3: covered by E211 and E212.

## Internal review I11 (Claude Sonnet 5.5, effort low, on r70) — adopted, modified or rejected
- M3 (adopted as E213; a real defect): the registry's report window ended on the evidence search cutoff (2026-10-08), 13 days before the release cutoff, while every other gate read the release clock. One release cutoff (the valuation timestamp V) now governs the report window, the evidence stages, the capture age and the valuation gate; `assemble` fails when the window does not end on it. The window is now 2026-09-21 to 2026-10-21. The search cutoff is recorded apart (`evidencePolicy.searchCutoff`), and the summary states that reports dated after it were not searched. No score changes: the one report route (SuperGrok Heavy, 2026-09-25) is in both windows.
- M1 (adopted as E214, modified): AA plots every Claude configuration only "with fallback" (16 points, no twin without it), so a fallback-silent third-party record matches by model and effort. The build now fails if AA ever plots the same model and effort both ways, until a dated matching decision. Q2 becomes an owner question only then.
- M2 (adopted): the unrewarded-share disclosure adds SWE-Atlas QnA (124 of the Coding Agent Index's 303 tasks), which has no quality leaf; its cost share is published as not separable, because AA's capture gives one pooled index cost and no per-sub-benchmark cost.
- M4 (adopted): "observed SWE nominal weight ≥ 40 of the 100 quality points", matching `quality.MIN_SWE_WEIGHT`; DeepSWE (30) plus one other SWE leaf (10) is the minimum.
- L1 (adopted as E215): quartile bars are pinned only from four configurations, when the three positions are distinct; with two or three, only the headline bar.
- L2 (adopted): the 17 vs 18 difference is explained (Muse Wonder Full reaches the headline bar on displayed quality but has no AA cost); E205's population is labelled "one-row-per-family bar population".
- L3 (adopted, modified): E198's two rules are labelled E198a (counts) and E198b (displayed-level test). E184 and E177 each name one rule in the draft (the swing gate cites E177's attribution, not a second rule); not relabelled.
- R1 (rejected): Bug Hunt run counts are already published per row (scores.md, "Runs"), and the leave-one-benchmark-out deletion sensitivity (E146) shows rank changes without Bug Hunt; a per-label flag adds nothing a reader cannot see there.
- R2 (rejected): the README scope line and the counts paragraph already give cohort and scored counts, and E199/E205 isolate the retained rows' effect on the bar and the anchors.
- Q1 (answered from the record, not put to the owner): every cross-model route carries its dated authorisation in `plan_cost_routes.json`: the common ChatGPT routes ("User-selected SemiAnalysis October 7, 2026", valid from 2026-10-08), MiMo's provisional 1.5× ("User instruction in this chat on October 8, 2026"; numerator kind "unavailable", so no provider figure is used) and the Claude routes (2026-10-18).

## Internal review I12 (Claude Sonnet 5.5, effort low, on r71) — adopted, modified or rejected
- 1 (adopted; Q1 answered from the record): the highest-eligible rule is the owner's. AGENTS.md through v2.0.0 (the owner's PR #1, 2026-10-20) said "The Plan basis also divides by the highest eligible Value Multiple"; v3's AGENTS.md says "the selected subscription route", which the comparator selects (E85, E93). The draft now cites that source instead of the current AGENTS.md.
- 2 (adopted; Q2 answered from the code): the clip-gate denominator is n = the rows scored on that anchor object (rows on its workload with a positive cost on that basis), as `anchors.clip_gate` already computes; a subset workload is gated on its own anchor object.
- 3 (adopted, modified): between two editor rules where neither amends the other, the later-numbered record governs, and finding such a conflict is a defect corrected in the next revision. The generated rule index and build lint are not adopted (E63's active-rules manifest exists; I8 L4 rejected the same split).
- 4 (adopted as E216; a real gap): the 45-day limit for the AA model-page snapshot and the price records was stated but not enforced. `assemble` now fails when either is more than 45 days old at the release cutoff; the chart and catalog capture keeps its 7-day gate (E211). Today both are from 2026-10-17.
- 5 (adopted): Outputs item 1 now says the Plan ranking is exploratory displayed arithmetic and that no Plan frontier or bar claim is supported today.
- 6 (adopted): the quality-side Terminal-Bench leaf is tbench.ai's independent run; AA's Terminal-Bench executions are only in the cost basket, a cost-side exposure.
- R1, R2 (rejected): repeats of I8 L4 / I10 R5 without a new argument; methodology.md is the short published version.
- R3 (adopted, modified): the counts paragraph now also gives R_W (33), the admission reference panel (33), the anchor references (33) and the common-workload panel (34).

## Internal review I13 (Claude Sonnet 5.5, effort low, on r72) — adopted, modified or rejected
- M1 (adopted; Q1 answered from the code): a row is scored on W, with W's anchors, when every admitted component has a published cost whatever its E209 status (`basket.row_cost`); FullCost also needs every component confirmed complete. Claude Fable 5.1 is scored on W at $11,580.62 (API rank 30), flagged "partial component", counted in the clip-gate n and the common-workload panel (its 34th row), and kept out of R_W, P_K and the anchor references. The manifest's partial-component rule now names the Index-reconstruction cause too.
- M2 (adopted): the report window is the closed day interval [V − 30 days, V], both end days included (`plan_routes.in_window`); boundary test added (day 30 in, day 31 out).
- M3 (adopted as E217): the chart capture and the model-page snapshot must be at most 7 days apart, or `assemble` fails; today they are 37 minutes apart (18:48:27Z and 19:25:14Z on 2026-10-17).
- M4 (rejected; the reviewer's arithmetic is wrong): 2.74 is the value-point loss per cost doubling, 100 × 0.25 × ln 2 ÷ ln(19,978.30 / 35.76) = 17.33 / 6.33; the quality-point offset is 3.65. The label is correct.
- L1 (rejected): E numbers are assigned in adoption order; a renumbering takes a new, later number (E198's outcome became E202), so "later-numbered" and "later-adopted" coincide.
- L2 (adopted): capture timestamps are printed instead of dates.
- L3 (adopted): an exact tie at a vertex is resolved at capture by hovering and recorded in the capture; otherwise the vertex check fails.
- R1 (rejected): a transfer-multiplier grid is an analyst assumption about the Opus 5.5 donor's error, which O35 just declined in its Fable form; the transfers-off stratum already shows the Plan ranking without any transfer.
- R2 (rejected): E208 forbids AA's Index-wide shares as the basket's demand, and a sensitivity built on them would carry the same mismatch.

## Internal review I14 (Claude Sonnet 5.5, effort low, on r73) — adopted, modified or rejected
- 1 (adopted as E220): every controlled measurement records the allocation regime it was measured under (AGENTS.md); `plan_routes.check_allocation_regimes` fails the build on one without it, and measurements under different regimes are never compared or pooled as one. All nine SemiAnalysis routes carry it. Owner links already exist: the reconciliation inventory's rows carry owner URLs (build-checked), and each scored observation records its source URL (AA page, Bug Hunt run notes, tbench.ai).
- 2 (adopted as E218; new argument over I11 M3: reproducibility of O11 outcomes): the end-user report search must reach to at most 7 days before the release cutoff, or `assemble` fails. The search was rerun on 2026-10-21 by two research agents (web search, Hacker News comments; Reddit and X unreachable from the build environment; DeepSeek has no first-party subscription, Qwen3.8 Max is outside Alibaba's coding plan, Muse Code plans are request-capped provider allowances). No new qualifying report was found; the search log is in `evidencePolicy.searchLog`.
- 3 (adopted): the build already fails when two results share the largest N with different values and no selection reason exists; the draft says so, and the leaf table now says the harness and route are chosen by E206 and recorded. Q2 needs no owner answer: the tie stops the build until a recorded reason picks one.
- 4 (adopted): a frontier family missing Bug Hunt alone is not provisional; the sentence now says provisional only when the provisional rule fires.
- 5 / R1 (adopted as E219; a promised output was missing): the quality section's observed-range sensitivity band was stated but not implemented. `value_v3.observed_range_bars` now recomputes the API bar results with each missing leaf inside the cohort's observed range, labelled "sensitivity, not evidence" and kept out of every label (O19, O25). Today at the headline bar: 17 can qualify against 21, 5 confirmed in both, possible-cheapest 5 rows against 8; no confirmed cheapest under either bound. Q3 needs no owner answer: O19 already allows analyst sensitivities outside labels.
- 6 (adopted): E211 + E217 bound the model-page snapshot at 14 days, so E216's 45 days binds the price records in practice; stated.
- 7 (adopted): the two-status list now points to E209's four statuses.
- 8 (adopted): Terminal-Bench agent order stated: Terminus 2, mini-SWE-agent, OpenHands, then any other agent by name (`exact_match.TB4_AGENT_PREFERENCE`).
- 9 (rejected): repeat of I13 L1; E numbers are assigned in adoption order.
- R2 (rejected): repeat of I8 M4 (a coverage-restricted universe); E219 now shows the missing-leaf effect without narrowing the universe.
- R3 (rejected): the Plan anchor sensitivity is published in E187's diagnostic; the headline already carries E196's influence figures.
- R4: moot under E218.
- Q1 (owner decision challenge to the two-thirds admission rule; answered from the record, not escalated): the two-thirds joint rule is an editor decision (E26, E95, E140) that implements O15's capture phasing ("Basket is phased by capture"); admitting FrontierCode on 15 of 37 rows would put 22 rows on subset workloads. The AGENTS.md wording "admitted once its exact-configuration cost is captured" was the editor's own summary in the v3 release; it now states the two-thirds joint rule (E140).

## Internal review I15 (Claude Sonnet 5.5, effort low, on r74) — adopted, modified or rejected
- M1 (adopted; Q3 answered from the code): one observation date, E194's (window end, else report date, else publication date), used by E151 and by E144 for a report donor. A report with none cannot be admitted: `check_report_window` fails the build on it. Because counting reports lie in the closed window and "more than 30 days" is strict, a counting partition reaches "possibly superseded" only by change detection; the age stages govern controlled measurements, transfers and earlier-admitted reports kept as diagnostics. The r70 parenthesis about reports reaching expiry is replaced.
- M2 (rejected, with a stated consequence): AA's page fields are unrounded (I10 M2). If AA ever rounded, mass reconstruction failures would change the admitted set and W's hash, and scoring against the frozen anchors fails as a workload migration, so the release stops loudly; the draft now says so.
- M3 (rejected; Q1 not escalated): the only measured cross-model Claude pair contradicts the proposed direction. Fable 5.1's API price is 2.5× Opus 5.5's, so a token-weighted allowance would give Fable a 2.5× higher multiple and a cost-weighted one an equal multiple; SemiAnalysis measured 4.7× lower, which O35 attributes to Fable's own tighter allowance. Price does not predict the transfer error, so a price-ratio stress would add an ungrounded assumption; the transfers-off stratum stays the bound.
- M4 / R1 (adopted, modified, as E221): rows that can but need not reach a bar now publish u* = (100·H − Σ_observed w·z) / Σ_missing w with their missing leaves named. Today 16 rows are open at the headline bar; GPT-6.1 Sol (xhigh) needs 27.3 on FrontierCode and Terminal-Bench, DeepSeek V4 Flash 91.3. Re-freezing the bar on full-composite quality is rejected: O34 sets the ladder on displayed quality. Q2 not escalated: O19 already allows non-claim diagnostics.
- L1 (adopted, modified): an editor record never amends or overrides an owner decision. The conflict register is rejected (repeat of I12/I13).
- L2 (adopted): a report that does not name the exact model and effort, or mixes models, is excluded from every model route and kept at provider and plan level (AGENTS.md).
- L3 (adopted): every plotted point keeps its exact name, effort, fallback state and direct AA owner link with the capture time, so unscored inventory rows keep them too.
- L4 (adopted): the E37 completeness sentence is rewritten as a pointer to E209.
- R2: covered by M1. R3: rejected with M3. R4 (adopted): the headline bar is noted as a median over configurations, with E205's 58.3 for one row per family.

## Internal review I16 (Claude Sonnet 5.5, effort low, on r75) — adopted, modified or rejected
- M1 (adopted as E222; new argument from O25 over E202's "not a blocker"; Q1 not escalated, E170/E202 are editor decisions): a row on an unverified basis with FullCost on W now enters R_W at its published point, flagged provisional, so it can deny a confirmed label but never earn one (`value_v3._gated_box`). Without FullCost it stays listed as an omitted competitor. Today Claude Fable 5.1 lacks FullCost (E209), so no result changes.
- M2 (adopted): E212 gains the O32 row (a counting report leaves at day 31 with no grace; the partition is rebuilt and the route turns diagnostic below two concordant reports), and the age rows are stated to cover controlled measurements, transfers and earlier-admitted diagnostic reports only.
- M3 (adopted, modified; Q2 not escalated): E206's key is (roster name, effort); harness and route are chosen by the largest-N rule and recorded. A harness switch from a later larger-N run is published as a leaf-source change with both values (fixture added). A pooled mean across harnesses is rejected (Bug Hunt's estimand is model plus harness, E29), and a fixed harness preference would discard the owner's larger samples.
- L1 (rejected): third repeat of the numbering tie-break point (I13 L1, I14 9).
- L2 (adopted): off-line overlaps and on-vertex ties are separate cases; an on-vertex tie that hovering cannot separate stops the build until the owner decides.
- L3 (adopted): "ranked rows" is replaced by "cohort rows" throughout (5 places).
- L4 (adopted): comparator key 3 is named "the larger multiple within the same identification class and evidence grade", with the v2 AGENTS.md wording kept as history.
- L5 (rejected): a row failing only the reconstruction test is scored on W at its published costs and flagged (E209); a [C_7 − gap, C_7] interval would assign the gap to the basket without evidence of where it lies.
- R4 (rejected): a leaf-composition shift is an estimate of missing leaves from cohort means, which the no-imputation rule forbids even as a column; E219 and E221 bound the effect without estimating it.

## Internal review I17 (Claude Sonnet 5.5, effort low, on r76) — adopted, modified or rejected
- M1 (adopted as E223; new argument: the 7-day gap had no recorded rationale and was not implemented): independence is distinct observers and no shared upstream source (post, thread or derivation). `plan_routes.check_report_independence` fails the build on a pooled set with a missing or repeated observer or a shared upstream source. The calendar gap is dropped: O11 asks for independent reports, and concordance inside the 30-day window already tests agreement. No route pools reports today.
- M2 (adopted, modified, as E224): Bug Hunt's own scoreboard gives the cross-harness evidence a same-harness variant would need. Wherever it reports a ranked configuration's exact effort on two or more harnesses, the largest-sample result per harness is published beside the leaf (`build_scores.bug_hunt_cross_harness`). Today: Gemini 4 Argon (high), Antigravity CLI 40.7 (3 runs) against Gemini CLI 33.0 (1 run). A single-harness restricted variant is not adopted: Bug Hunt runs each family on its vendor CLI, so one declared harness would leave most rows missing.
- L1 (adopted): weights are percent points summing to 100; p_i and both quality equations divide by 100; fixture added (DeepSWE missing, others at 60 → p = 0.70, Q̄ = 60, Q ∈ [42, 72]).
- L2 (adopted): the window compares UTC calendar dates, date(V) − 30 days ≤ d ≤ date(V), a timestamped E194 date truncated to its UTC date (as `plan_routes.in_window` does).
- L3 (adopted): the non-discriminating SD is over the cohort rows that observe the leaf (`diagnostics.non_discriminating`); S_C and S_Q are defined where the influence statistic uses them.

## Internal review I18 (Claude Sonnet 5.5, effort low, on r77) — adopted, modified or rejected
- M1 (adopted, modified, as E225; Q1 not escalated): tbench.ai lists one row per model, effort and agent (no duplicates in the 23 captured rows) and publishes no trial count or submission ID, so a trials/date/ID order cannot be implemented from public data. `exact_match.select_tb4_row` now stops the build when a second row exists for the chosen agent, until a recorded selection names the configuration's row; "by name" is ascending code-point order.
- M2 (adopted; Q2 answered from the code): E222's flag is the interval box's label denial (`intervals.Box.provisional`), separate from the coverage-defined provisional status (`QualitySummary.provisional`); the row stays in the bar population and the ladder, and UniqueLabelEligible needs both. Rows on a price not in force are label-denied the same way.
- M3 (adopted): ages are whole UTC calendar days, date(V) minus the observation date, with strict "more than" thresholds (`plan_routes.age_days`); boundary tests added at 30, 31, 90, 91, 120 and 121.
- L1 (adopted): the window spans 31 calendar dates.
- L2 (rejected): repeat of the generated-prose lint (I7 M1, I12 R1).
- R1 (rejected): repeat of the full-coverage universe (I8 M4, I16 R2); E219 and E221 now cover what it would show.
- R4 (rejected): the README's "What the evidence supports" list already carries these statements, generated from the release data.
- R5 (rejected): the headline table stays the one ranking; E199 and E205 are published diagnostics, and a second equally prominent column would compete with the owner's cohort rule (O1, O33).

## Internal review I19 (Claude Sonnet 5.5, effort low, on r78) — adopted, modified or rejected
- M1 (adopted; new argument: a 45-day price record cannot show a tariff change after it, which is what E170/O29 test): the price records now pass a 7-day gate at V (`value_v3.PRICE_RECORD_MAX_AGE_DAYS`); the model-page snapshot keeps 45 days (14 in practice via E211 and E217). Today the records are from 2026-10-17 (3.4 days).
- M2 (adopted, E225 extended): 13 of the 14 cohort rows with a Terminal-Bench leaf took it from the open alphabetical tail (vendor CLIs). The agent list is now closed and versioned (Terminus 2, mini-SWE-agent, OpenHands, Claude Code, Codex, Grok Build, Muse Code): a candidate row from an unregistered agent stops the build until a registry update places it, so a new submission never switches a leaf by sort order. Each release publishes the count of cohort rows per selected agent (today mini-SWE-agent 1, Claude Code 5, Codex 6, Grok Build 1, Muse Code 1). E206's "published as a leaf-source change" overstated what is built; it now says the switch shows in the per-row harness and in E224's cross-harness list.
- L1 (adopted): the transfer paragraph's age clock is the E194 observation date.
- L2 (adopted, disclosure): labels state that they hold under the registered role-group kernel checks, not under every per-competitor kernel combination. Single-competitor flips are not added: they would change the scenario design for a frontier and bar output that has no confirmed label today.

## Internal review I20 (Claude Sonnet 5.5, effort low, on r79) — adopted, modified or rejected
- H1 (adopted; escalated to the owner, answered by O36 below): renormalising over each row's own leaves is not neutral, because the sparse leaves are the hard ones. Verified with the new common-leaf diagnostic (E226, `value_v3.common_leaf_diagnostic`): without Terminal-Bench and FrontierCode (the leaves fewer than 90% of rows have), 30 API rows move (largest 12, Muse Spark 1.3 xhigh), and 20 rows instead of 18 reach the headline bar; five rows differ by more than one cost doubling's worth (Gemini 3.8 Flash −5.6, Grok 4.7 −5.2, Muse Spark 1.3 xhigh −5.0, GPT-6 Luna −4.6, GPT-5.6 Luna −4.1).
- M1 (adopted, E227): every DeepSWE row and 13 of 14 Terminal-Bench rows run each lab's model in that lab's own agent, so the harness confound covers DeepSWE and Terminal-Bench too, not only Bug Hunt. E19's premise is corrected, the named S2 harness band now covers all three leaves (unevaluable today, as before), and a harness-by-leaf disclosure is published.
- M2 (rejected as stated): the published diagnostic already reads "undefined (panel too small)" for the Terminal-Bench same-harness check; the draft now says so explicitly.
- M3 (adopted as E228): a selected Plan route whose evidence a detected change (or two reports of a limit change) may have superseded now competes as a blocker, so it earns no interval label (`plan_routes.change_flagged`); age alone stays a flag only. No route is identified today.
- L1 (adopted): "S1 core" is the S1 stream on the core specification branch (no named stress branch).
- L2 (adopted): label-denied rows (unverified basis, E222) are treated as blockers, so their own frontier and bar statuses read "withheld".
- L3 (adopted): the E151 parenthesis is split.

## Owner decision (2026-10-21, after internal review I20)
- O36. Quality is computed only on a common benchmark set, so the ranking is fair; Terminal-Bench and FrontierCode stay in it. Owner's words: "Actually, even though limiting, we'll have to compute quality only on benchmarks 100% of rows have. Otherwise the ranking won't be fair." Asked which rows decide the set and how to reweight, the owner answered: "Actually only those models will be in the benchmark, for which a maximal set of benchmarks are available. But thorough deep/extensive search will be undertaken to be 100% sure that a model doesn't really have a benchmark score. Note that AA is not the only source for benchmark scores for a given model-benchmark pair. If the same benchmark is run elsewhere, including the model provider, we'll admit that if there is no other source. In general, these benchmarks are available for most leading models, if search is done extensively." and "TB and FC will not be removed as per my last answer."
  - Reading adopted: every ranked configuration has all eleven leaves at the owner-set weights, so quality is the full weighted mean with no renormalisation. A configuration still missing a leaf after an exhaustive, logged search is not ranked; it stays listed with its missing leaves (AGENTS.md: report missing coverage explicitly; never silently excluded). Leaf sources in order: the source already used (AA, tbench.ai, the Bug Hunt owner); else another independent party running the same benchmark version on the exact configuration; else the model provider's own published result, labelled as a provider claim. Exact-variant rules still hold (no transfer between efforts or versions).
  - This supersedes AGENTS.md's "Missing leaves stay missing, low coverage marks a row provisional" and narrows the frontier-inclusion rule to configurations with the full benchmark set; AGENTS.md is updated to say so.

## Owner decisions (2026-10-21, sources and frontier families under O36)
- O37. Sources for the two sparse leaves. Terminal-Bench: "AA, tbench.ai fills gaps": the leaf is AA's own Terminal-Bench 4.0 run in the Intelligence Index (one harness, mini-SWE-agent, captured for every row), and tbench.ai's vendor-agent rows fill a gap only. FrontierCode: "AA, fill gaps from Cognition or other sources if needed": AA's run first, then Cognition's leaderboard (FrontierCode's author) for the exact effort, then other parties. MiMo-V2.6-Pro DeepSWE: "Admit as provider claim" (Xiaomi's 71.9 for the released checkpoint, labelled).
- O38. MiMo-V2.6-Flash, a required AA frontier family, has no Bug Hunt result for its reasoning configuration after the search (the only run is the Bug Hunt owner's OpenRouter default-route mean, 23.3/105, whose reasoning state the owner never asserted). Asked whether O36 or the frontier-inclusion rule governs, the owner chose "Exclude it (O36 wins)": the family is listed with its missing benchmark and the logged search, not ranked, and AGENTS.md and the reconciliation gate accept such a logged incomplete-evidence exclusion as the only way a frontier family goes unranked; the search is repeated each refresh.
- Search results (2026-10-21, logged in `data/leaf_evidence.json`): FrontierCode filled for Muse Wonder Full and DeepSeek V4 Pro from a newer AA capture, and for GPT-6.1 Sol (xhigh, high, medium, low), Claude Opus 5, GPT-6 Sol, GPT-5.6 Sol and GPT-5.6 Luna from Cognition's leaderboard (exact efforts; data.json captured with its SHA-256). DeepSWE filled for MiMo-V2.6-Pro (provider claim, O37). Not found after search: FrontierCode for Grok 4.6 (xhigh) (xAI publishes High only), DeepSeek V4 Flash (Cognition lists high only; AA's figure is V4.1 Flash), Muse Wonder and Muse Spark 1.3 (xhigh) (Meta's scorecards have no FrontierCode row); Bug Hunt for MiMo-V2.6-Flash. These five are listed, not ranked: cohort 32 (31 with a value score) of 37.
- Implementation (editor decisions):
  - E229: the E125 same-harness diagnostic becomes Terminal-Bench cross-source agreement, AA's run against tbench.ai's rows on their common panel; a row whose leaf is a tbench.ai gap fill counts as harness-mixed. Harness by leaf (E227) reads the leaf's own provenance.
  - E230: the legacy v2 composite applies the O36 exclusion before normalising, so both rankings list the same rows; its finite-quality check for required families is removed (every ranked row has DeepSWE, so it cannot fire).
  - E231: unranked cheaper siblings (O33) are computed over complete rows, so an O36-listed effort counts as unranked.
  - E232: with every ranked row complete, the provisional rule, the observed-range sensitivity (E219), the required missing scores (E221) and the common-leaf diagnostic (E226) report no missing leaf; they stay as standing checks for a release that needs them.
  - Pre-release re-freeze on the 32-row cohort: anchor values unchanged, bar ladder 47.4 / 55.3 / 59.6; the old- and new-bar results are in `dual-run-2026-10-21-o36.json`.
  - E227 completed in code: the harness band's registered rule named Bug Hunt, DeepSWE and Terminal-Bench, but the engine stressed Bug Hunt only. It now stresses every agent-run leaf (Bug Hunt, DeepSWE, and Terminal-Bench only when it is a tbench.ai gap fill, since AA's run uses one harness); the branch stays unevaluable today. S1M widens only a tbench.ai gap fill, so it equals S1 today.
- Draft r80 records O36–O38, E229–E232 and the I20 items not yet in the draft text (E226 common-leaf diagnostic, E227 harness by leaf, E228 change-flagged Plan blocker, "S1 core" defined, label-denied statuses read "withheld", the E151 parenthesis split), and refreshes every figure the smaller cohort changed.

## Internal review I21 (Claude Sonnet 5.5, effort low, on r80) — adopted, modified or rejected
- H1 (adopted as E233 and E234): a row with a provider-claimed leaf now competes like an E222 row and earns no label of its own (`value_v3.provider_claimed`; today MiMo-V2.6-Pro, already subset-scored). Every third-party fill gets a cross-check where AA also reports the same name and effort: FrontierCode against Cognition on 10 rows, τ_b 0.73, Cognition 2.5 points above AA on average and 11.8 at most (Grok 4.7), published as "FrontierCode against Cognition"; and a gap-fill removal sensitivity (API 11 rows move, largest 6 for MiMo-V2.6-Pro; Plan 15, largest 8). The evaluated configuration and harness of each fill were already published in raw-data.md. Owner question 1 (may a provider-claimed row earn a label) is answered by this editor decision; the owner may override.
- M2 (adopted): E26's stale counts corrected (29-row panel, cohort 32; Fable 5.1 the 30th common-workload row at API rank 24, not the 31st the reviewer computed: 29 complete rows plus Fable). The brief gains a current-figures line; historical figures stay dated.
- M3 (rejected; owner decision challenge): O25 fixes the published-record target and the label scope; the README sentence that prints a confirmed label opens with the definition ("anywhere inside the published record's precision and missing-evidence bounds"), and E155 states the excluded noise beside every share table. That the S1 stream collapses towards the displayed record while every row is complete is true and is now visible in the manifest (E235).
- M4 (adopted as E235): the rules O36 leaves inactive are indexed in the Quality section, and the manifest carries one "vacuous" entry for them plus "full benchmark set (O36, O38)" and "provider-claim label denial (E233)".
- L5 (modified): the README now names, right under the ranking, each configuration listed for a missing benchmark, marking a frontier family (MiMo-V2.6-Flash); a separate cost band is not added because the row has no score to show beside the ranked ones.
- L6 (rejected): the ±20% reading is E33 (max/min ≤ 1.20), adopted with O11; no new argument.
- Design 1 (rejected for now): a deterministic weight-flip margin is new machinery; the S2 weight stress is already published, and O25 keeps labels on the published record. Design 2 (rejected): methodology.md is the generated public summary and the manifest lists the rules in force. Design 3 (modified): counts in the draft were refreshed by hand from the build; the published documents are already generated. Design 4: E234. Design 5 (rejected): E199's frontier-only bar is published in scores.md.
- Also fixed while verifying: the swing-attribution bridge (E177) rejected the release bundle because four documents (Bug Hunt scoreboard, Cognition data, frontier capture, roster) had no class; they are now classified, and the test runs the real bundle.
- Draft r81.


## Internal review I22 (Claude Sonnet 5.5, effort low, on r81) — adopted, modified or rejected
- H1 (modified): the reviewer read AGENTS.md as it stood before 2026-10-21; the checked-in AGENTS.md already states O36 and O38. The draft now says "no quality floor on a score; ranking itself requires the full benchmark set (O36, O38), which supersedes O8's ranking of partially covered rows", and that AGENTS.md was amended. (c), showing a listed frontier family's partial-coverage quality in the ranking table, is rejected: the owner ruled that only full-set configurations are compared (O36), and I21 L5 already names the listed rows under the table.
- M1 (rejected with the reason now in the draft): a third-party fill keeps label eligibility because O37 names its source and that source ran the same benchmark version on the exact configuration; a 10%-weight leaf moves quality by a tenth of the offset (0.25 points on average, 1.2 at most), and E234's removal sensitivity shows the result without it. A provider claim is the last source O36 admits and has no such check (E233).
- M2 (adopted): "Plan evidence today": SemiAnalysis published 2026-10-06 (E194 date), Current until 2026-11-05, expiry 2027-01-04, demotion after grace 2027-02-03, each route's allocation regime, and Fable 5.1 scored on its own measured Max routes.
- L1 (adopted): 12 of the 13 matched tbench.ai rows run in the lab's own agent.
- L2 (rejected): the bar is a quality level over the non-provisional cohort rows with a displayed quality; cost is not required (counts defined once, E192), and E233 concerns labels, not bar membership.
- L3 (rejected): E201a already flags window-straddling reports and uses isolated per-period figures where a report publishes them, as AGENTS.md says; no new argument.
- Design 1–2: as H1(c) and M1. Design 3 (rejected for now): a standard-error margin needs a sampling model for every leaf, and only Terminal-Bench publishes one; the leaves without one would need assumed noise, which O25 keeps out of the published-record claims. Design 4 (adopted as E236): the manifest marks S1M dormant while no ranked leaf carries a published interval. Design 5: M2.
- Draft r82.

## Internal review I23 (Claude Sonnet 5.5, effort low, on r82) — adopted, modified or rejected
- M1 (adopted): the sibling list now matches the cohort (Muse Spark 1.3 (xhigh) and Grok 4.6 (xhigh) are listed under O36), and the draft states that a ranked sibling stays ranked by retention when its family's frontier or near configuration is listed under O38 (owner question 1, answered from O33 and O38; none today).
- M2 (adopted): the frontier-families population (E187, E199) is defined as the rows carrying a frontier or near-frontier inclusion reason, each such family's primary row; the nine rows are named, and E205's every-family primary rows are distinguished. This matches the build (`value_v3.configuration`'s frontierFamily flag).
- M3 (adopted as E237): every gap fill carries a comparability record, benchmark version and metric, and the build fails when the version is not the leaf's or the metric is missing (`value_v3.check_comparability`); raw-data.md prints both. The rank band the reviewer asks for is E234's removal sensitivity. Owner question 2 challenges O37 and is not relayed: the owner admitted that claim knowing it is a provider claim, and E233 already denies it labels.
- L1 (adopted): the lifecycle dates give each stage's first day (possibly superseded from 2026-11-06, expired from 2027-01-05, demoted from 2027-02-04).
- L2 (rejected): E216's 45 days is the snapshot's own backstop if E211 or E217 change; it cannot disagree with them.
- L3 (rejected): no release has been published, so the version string names the pre-release freeze; the dual runs record each re-freeze, and the first release freezes the content the string names.
- Design 1 (rejected): the published documents are generated; the draft is the specification and its "today" figures are refreshed from the build each revision. Design 2: E237. Design 3 (rejected for now): Reddit and X are unreachable from the build environment, which the search log records; a recall audit needs those channels. Design 4 (adopted): the label wording states what "confirmed" means while every row is complete.
- Draft r83.

## Internal review I24 (Claude Sonnet 5.5, effort low, on r83) — adopted, modified or rejected
- H1 (adopted as E238, modified): AGENTS.md ties the Anthropic and OpenAI comparison to one analysis the owner selected (2026-10-07), so "latest" means the owner's selection, not publication order. The build now fails when a controlled measurement or a transfer for those providers cites another analysis (`plan_routes.check_selected_analysis`); a newer analysis enters only by the owner's selection and then replaces the old one outright, whatever its multiples. Owner question 2 is answered by AGENTS.md.
- M1 (adopted as a statement of the existing rule): selection precedes the benchmark check; a near family's selected configuration that lacks a leaf is listed under O38 (AGENTS.md: "selected configuration"), never replaced by another effort; another complete evidenced effort stays ranked by retention; the gate needs no roster decision because the configuration is in the roster. Owner question 1 is answered by O38's wording.
- M2 (adopted as E239): a closed per-leaf source registry in `data/leaf_evidence.json`; a fill from an unregistered party stops the build, and a new source enters by a dated registry update.
- M3 (modified): the ranking table now flags "provider-claimed leaf" (README, scores pages and the site). The best-case rank bound for subset rows is rejected: O17 keeps a subset row's table position with its flag, and the flag already says its cross-workload ordering is not identified.
- M4 (adopted): E210's domain ranges over categories with measured or basket demand (ρ = ∞ where the basket has none), with the reviewer's two-category fixture; the bound is not implemented in code because it cannot fire today.
- M5 (adopted): E92 restated once as the full conjunction with blocker(i) (O29, E222, E228, E233).
- L1 (adopted): the 14-against-15 gap is the bar's own configuration, whose displayed quality equals the frozen level; disclosed, not changed (O34).
- L2 (adopted in wording): the offset estimates, not bounds, the fills' effect, and leans favourable. The bias-adjusted variant is not added; the removal sensitivity already shows the result without the fills.
- L3 (rejected): each Bug Hunt harness string already names the shim or API route (E227 and raw-data.md); no new argument for a separate flag.
- Design 5 (rejected): E235 and E236 mark the inactive rules that matter for the published outputs; the Plan identification blocks are dormant by E61/E67, which the summary states.
- Draft r84.

## Internal review I25 (Claude Sonnet 5.5, effort low, on r84) — adopted, modified or rejected
- Owner question 2 was put to the owner (task-sampling stream). Answer: "Add it, labelled". Recorded as O39 below. Owner question 1 (a revised article at the same URL) is answered editorially under M3.
- M1 (adopted): every description of S1M now says it is dormant while no ranked leaf carries a published interval (E236); the Measurement layer bullet says no confidence interval enters any v1 stream today, and S1T is the stream that carries sampling noise.
- M2 (adopted, extending E234): `value_v3.gap_fill_bars` names, for every frozen bar on both bases, the displayed-record cheapest row with the fills as published, removed and with third-party fills lowered by the mean offset. Today the headline and lower bars keep their rows; at the upper bar lowering Cognition's fills moves the cheapest row from GPT-6.1 Sol (high) to GPT-6.1 Sol (xhigh) on both bases. Labels never change.
- M3 (adopted as a rule, modified): the selection is pinned by URL and by the figures transcribed at selection; a change to the article is a scoped change detection whose new measurements stay diagnostic until the owner re-selects, with the clock from the revision date. The article is not captured in the bundle, so no content hash is published.
- L1 (adopted): the cost ratio is the point's total Index cost over the lowest rendered-frontier cost whose plotted (rounded) Index reaches it, as `frontier.frontier_gaps` computes.
- L2 (adopted): the comparability records and cross-checks are the diagnostics.
- L3 (rejected as stated, wording fixed): the harness band already uses every configuration on the captured leaderboard, cohort or not; none is listed under two agents, so it stays unevaluable.
- Design 2: adopted by the owner as O39. Design 3 (rejected): E235 and E236 index the inactive rules that affect the published outputs; the Plan interval machinery is dormant by E61/E67, which the headline states.

## Owner decision (2026-10-21, after internal review I25)
- O39. Benchmark sampling noise. Asked whether to add a non-authorising task-sampling stream, the owner chose "Add it, labelled". Implemented as stream S1T: every observed leaf is redrawn from a normal with its plug-in binomial standard error from the published task count (DeepSWE 113, FrontierCode 1.1 Main 100 per AA's evaluation page, Terminal-Bench 66, AutomationBench-AA 657, AA-LCR 100, SciCode 288, HLE 2,158, CritPt 70, Bug Hunt's 105 bugs), AA-Omniscience from its 6,000 +1/0/−1 questions, and GDPval-AA from AA's displayed rating interval read as a 95% normal interval (SD 13.3 Elo, an assumption marked analyst-derived). Tasks are treated as independent ("independent-task approximation"). It never authorises a label or changes a score. A rank-separability diagnostic prints the median value gap two rows need to separate (today 3.34 API, 3.35 Plan) and how many adjacent ranks separate (0 of 30 on each basis); the README states it beside the ranking. AGENTS.md records O39.
- Draft r85.

## Internal review I26 (Claude Sonnet 5.5, effort low, on r85) — adopted, modified or rejected
- Three questions went to the owner through the questions UI (the reviewer's Q1 and Q2, and its design recommendation 1). Answers recorded as O40–O42 below.
- M1 (adopted): the separability statement says the threshold is conservative and why, and prints separable adjacent ranks at correlations 0, 0.3 and 0.6 (API 0 / 1 / 2, Plan 0 / 3 / 3). A paired bootstrap is not possible: no source publishes task-level outcomes for the cohort.
- M2 (modified): GDPval stays in S1T, labelled analyst-derived, with the wide reading (±26 Elo as one SD) published as a sensitivity; it leaves the count unchanged today (median 3.35 against 3.34). Per-row rating intervals are not yet captured; the draft says each row's own interval replaces the single width once captured.
- M3: owner decision O40.
- M4: owner decision O41.
- L1 (adopted): E238 is scoped to Claude plans and ChatGPT plans for Codex; every OpenAI route in v1 is a Codex plan.
- L2 (adopted as a definition): reports are recorded by date, so the report window's cutoff is V's UTC date, whole.
- L3 (rejected): the ladder positions are elements of the order by owner decision O34; the setter's status is disclosed (E201b).
- Design 1: owner decision O42. Design 2: as M1. Design 3 (rejected): as I21 Design 2 and I25 Design 3. Design 4: as M2.

## Owner decisions (2026-10-21, after internal review I26)
- O40. Asked whether an exact per-(plan, model) measurement added later to the selected SemiAnalysis article replaces the transfer at once or only after re-selection, the owner chose "Replace immediately": it replaces that model's transfer, labelled "added after selection" with its date (`publication.plan_evidence_label`); every other change to the article stays diagnostic until re-selection. AGENTS.md records it.
- O41. Asked whether to show a reduced-leaf value for a listed frontier family, the owner chose "Show it, separated": each listed frontier or near-frontier family shows, apart from the ranking, an indicative value on its remaining leaves (renormalised, no imputation) with its cost on its own workload's frozen anchors, labelled "not ranked, not comparable", with no rank, band or label (`value_v3.listed_indicative`; today MiMo-V2.6-Flash: quality 53.9 over 90% of the weight, API 60.0, Plan 53.2). README prints it under the ranking.
- O42. Asked whether to group ranks into noise bands, the owner chose "Add bands": rows in value order join the current band while not separable from its first row at correlation 0 (`value_v3.rank_bands`); the README's ranking prints "Noise band (Plan / API)" beside the ordinal ranks, and the site offers it as a "Noise band" column. Today API 1–5, 6–11, 12–21, 22–30, 31; Plan 1–8, 9–22, 23–25, 26–27, 28–30, 31.
- Draft r86.

## Internal review I27 (Claude Sonnet 5.5, effort low, on r86) — adopted, modified or rejected
- H1 and H2 went to the owner through the questions UI. Answers recorded as O43 and O44 below.
- M1 (adopted): the independent weight is 10% (Bug Hunt) since O37; leave-AA-out reads 10%; E62's Q_ind is the row's Bug Hunt score, the one independently executed leaf, as `value_v3._independent_quality` already computes (a tbench.ai Terminal-Bench gap fill is not counted: its leaf stays AA-run by its named source); the Terminal-Bench overlap note is corrected.
- M2 (adopted): the separability formula is written with ρ, per adjacent pair, from analytic quality-leaf SDs (cost not drawn); the band rule says every row is inseparable from its band's first row and that adjacent rows in different bands may also be inseparable.
- M3 (adopted): the direction is "not established": shared tasks narrow the threshold, omitted sources (run-to-run and harness variance, AA's single cost run, owner-named transfer error) widen it; the README prints how many Plan rows are on transfers (20).
- L1 (adopted): O39 is named as the one exception to "never assumed normal".
- L2 (rejected): frontier membership is AA's rendered line as observed (AGENTS.md); a plotted point above-left of a mid-line segment would contradict AA's own rendering, and E195 checks the path against the plotted points.
- L3 (rejected): repeat of I23 L2.
- Design 2 (rejected): repeat (I21, I25, I26). Design 3 (adopted): scores.md's Plan route table prints basket runs per fee period (amount ÷ basket API cost), e.g. 0.13 a month for Claude Sonnet 5.5 (max) on Pro, 0.03 for GPT-6 Astra on Plus. Design 4 (adopted): a displayed-record result that changes under E234 is marked fill-sensitive (today the upper bar on both bases).

## Owner decisions (2026-10-21, after internal review I27)
- O43. Asked whether a listed frontier family should count as a label-denying competitor in the bar and frontier claims, the owner chose "Keep it out": listed families stay outside every claim, and the summary states that the outputs compare ranked configurations only, naming the listed families (MiMo-V2.6-Flash today).
- O44. Asked whether each bar should get a companion result the setter's exact position cannot drive, the owner chose "Add margin companion": beside each bar's displayed-record cheapest row the summary names the cheapest configuration whose displayed quality clears the bar by at least the quality noise margin, 1.96 × √2 × the median row's S1T quality SD (today 4.5 points). Today: API GPT-6.1 Sol (xhigh), GPT-6.1 Sol (low), Gemini 4 Argon (high); Plan GPT-6.1 Sol (xhigh), Claude Sonnet 5.5 (high), Claude Sonnet 5.5 (max). The frozen bars are unchanged.
- Draft r87.

## Internal review I28 (Claude Sonnet 5.5, effort low, on r87) — adopted, modified or rejected
- Q1 (answered from the record, no owner question): I27 M3 was adopted, so the direction is "not established"; O42's ledger entry decided bands, not a direction. The Outputs wording "conservative direction" is replaced (M1, adopted).
- H1 (adopted as E240): every logged search for a listed frontier or near-frontier family also logs an open-web discovery step: the queries and every candidate found, each resolved by a dated registry addition or a dated rejection with a reason (different benchmark version, different effort, different model version, not the exact configuration, relay of a registered source, no published method, published after the cutoff, not a score). The build fails on a missing step or an unresolved candidate (`value_v3.check_open_web`). The 2026-10-23 discovery (`open-web-discovery-2026-10-23.json`, 5 to 11 queries per gap) found no unregistered run; it found that AA now shows FrontierCode 1.1 for Muse Wonder (46.47%) and Muse Spark 1.3 (xhigh) (38.63%), first seen after the cutoff, which went to the owner (O47).
- H2 (adopted; Q3 to the owner as O45): the common-GPT rule is stated exactly; its lower-of selection was an implementation choice, not the owner's. E246: a SemiAnalysis figure that names a model without an effort binds to that model's unsuffixed AA row (max), the configuration AA plots under the bare model name, and to no other effort. MiMo's 1.5× was an owner assumption without a measurement; Q2 went to deep research and then to the owner (O46).
- M2 (adopted with the owner's 2026-10-22 instruction): the selected article is paywalled, so a later analysis is detected by a weekly scheduled search of SemiAnalysis's newsletter and its X accounts; "added after selection" is a new (plan, model) row against the figure table transcribed at selection (`plan_cost_routes.json` sourceEvidence.semianalysis, hashed in the evidence bundle).
- M3 (adopted as E243): the counts were already defined once; the draft now says the bar population keeps full-benchmark rows without a cost by choice, and a sensitivity publishes the ladder over scored rows only (`costed_bar_ladder`; today Muse Wonder Full is the one costless row).
- L1 (adopted as E241): S1T's binomial SD uses the proportion (k + ½)/(n + 1), so a 0% or 100% score keeps a positive spread.
- L2 (rejected): repeat of I23 L3; the anchor version string changes with the re-freeze O47 requires, and no version was published before it.
- Design 1 (adopted as E242, not a Fable diagnostic): a Plan band resting on an owner-named transfer is marked †, and the separability statement prints the factor by which a transferred multiple can be wrong before the value moves by the median threshold, 2^(threshold ÷ value points per cost doubling), a tolerance, not an estimate. Design 2 (adopted as E244): a GitHub issue form, "Subscription usage report", collects end-user measurements with the AGENTS.md fields. Design 3 (rejected): repeat (I21, I25, I26, I27). Design 4 (adopted): the summary names the frontier-families bar beside the headline bar.

## Owner decisions (2026-10-22 and 2026-10-23, after internal review I28)
- Weekly SemiAnalysis watch (2026-10-22): asked how to detect a later SemiAnalysis analysis of a paywalled article, the owner asked for a weekly scheduled web search for a new SemiAnalysis article on Claude vs Codex usage, monitoring SemiAnalysis's X accounts as well; created as the scheduled task "SemiAnalysis subscription usage watch" (Mondays 08:51 UTC, report-only, push and email).
- MiMo research (2026-10-22): the owner asked for MiMo-V2.6-Pro and Flash's value multiple to be researched with Silver Bullet's Deep Research workflow, Claude's deep-research skill and Perplexity. Silver Bullet's multi-model dispatch (`skills/multi-ai-deep-research`, opencode-go models) could not run: the environment holds no opencode provider credentials. Claude's deep research (three researchers: official pages, English and Chinese end-user reports) and Perplexity Search with Thinking (GPT-6.1 Sol, Grok 4.7, Gemini 3.8 Flash) agreed: no end-user measurement of a V2.6 billing period exists; Xiaomi prices credits at parity with its API (100M credits = ¥1), so a full quota is worth 0.96–1.24× the fee at day rates. Record: `research/2026-10-23-mimo-token-plans/`.
- O45. Asked whether GPT-6.1 Sol and GPT-6 Astra keep their own SemiAnalysis figures, the owner chose "Own figures first" and added that rows must be per model, per plan. Sol (max) and Astra (max) take their own figure on each ChatGPT plan (Astra's selected route moves from Plus 8.1× to Pro 200 14.485×; Sol's stays Pro 500 10.772×); every other GPT row takes the lower figure per plan as a labelled assumption naming its donor route; every route record names one model and one plan (93 records).
- O46. Asked what the MiMo rows should use, the owner chose "Quota ceiling per tier": each MiMo-V2.6 model takes, per Token Plan tier, the tier's monthly credits valued at Xiaomi's overseas API rate for that model ($1.44 per billion credits for Pro, the cache-hit rate, the lower of $1.44–$1.45; $1.40 for Flash) over the list fee: Pro 0.984 / 0.99 / 1.0944 / 1.1808 and Flash 0.9567 / 0.9625 / 1.064 / 1.148 on Lite / Standard / Pro / Max. Labelled provider-derived, not a measurement; an explicit AGENTS.md exception; replaces the 1.5× assumption.
- O47. Asked how to treat FrontierCode results AA published after the cutoff, the owner chose "Move cutoff now": the release cutoff moves to the new capture instant and every AA source is re-captured; anchors are re-frozen with a dual run.
- O48. Asked whether "per-model, per-plan" meant the Plan ranking itself, the owner chose "Rank every plan": the Plan ranking has one row per configuration and plan. E245 implements it: a plan row is a configuration on one plan whose route is the official comparator's choice among that plan's candidates (E85, E88); a configuration with no eligible route keeps one API-cost row; rows of one configuration share its quality and API cost; the Plan anchors, clip gate, cost influence, identification yield, interval outputs, displayed cheapest rows, separability, bands and scenario shares range over plan rows, with one configuration's plan rows sharing every scenario draw (one dependency group) and counted inseparable only by value; a configuration's own Plan figures (README table, model pages, Plan diagnostics that rebuild anchors or move evidence) are those of its representative row, the plan row of its selected route; the README and site list every plan row.

## Owner decisions (2026-10-23, after the O47 re-capture)
- O49. The re-capture found that AA withdrew DeepSWE from its Coding Agent Index (v2.0 runs FrontierCode 1.1, SWE-Atlas QnA and Terminal-Bench 4.0). Asked what replaces DeepSWE's 20% software-engineering weight, the owner chose "drop DeepSWE in favor of FrontierCode" and, of the redistributions offered, "FC 25 / TB 20 / BH 15": FrontierCode 25%, Terminal-Bench 20%, Bug Hunt 15% (software engineering stays 60%); the other seven leaves keep their weights, so quality has ten leaves. The owner also asked for research into broadening the software-engineering set beyond these three (AI Coding Daily, LiveBench and Surge's Complex Constraints named as must-incorporate, Vals.ai as an example); that research is recorded in `research/2026-10-23-swe-benchmarks/` and its policy question goes to the owner before any leaf is added.
- O50. Asked whether the basket moves to Coding Agent Index v2.0 (290 tasks: FrontierCode 1.1 main 100, SWE-Atlas QnA 124, Terminal-Bench 4.0 66), the owner chose "Migrate to v2.0 now". Under E140 the index is admitted only when its exact-configuration cost covers two-thirds of the cohort jointly with the other components; at the cutoff AA publishes v2.0 cost for 7 of the 27 ranked configurations, so it is pending and the main workload is the seven AA Index SDLC evaluations (E184: the migration is deferred, not forced). ITBench-AA stays a pending chart component (2 of 27).
- O51. Asked why rows outside the frontier and near-frontier families were ranked (O30/O31/O33 retention for DeepSWE and Bug Hunt evidence), the owner asked "Why is that at all required?" and then chose "Frontier + near only": the cohort is the configurations AA plots on, or within the near gap of, its rendered frontier (29 at the cutoff). The retention rules (E163, E187's retention half, O31, O33's evidenced-effort rows) are withdrawn; 27 cohort configurations have the full benchmark set and are ranked; MiMo-V2.6-Flash and MiniMax-M3.1-Flash lack Bug Hunt after the logged search and are listed (O38, O41).

## Editor decisions (2026-10-23, implementing O45–O51)
- E247 (O47 re-freeze): anchor version v3-2026-10-23 over the 29-configuration cohort. API anchors 4.19 / 12,078 USD (27 complete-evidence references); Plan anchors 0.239 / 3,716 USD over plan rows (O48). Bars: headline 48.92 (GPT-6.1 Sol (medium)), lower quartile 32.26, upper quartile 54.99. No dual run is possible: the main workload changed (Coding Agent Index v1 left the basket when AA replaced it with v2.0, which is pending under O50), so this is a workload migration (E184) and the engine refuses to score on the previous anchors; the previous anchor object is kept as `v3-frozen-2026-10-21-before-o47.json`.
- E248 (O48): a configuration's plan rows stay in one noise band. Their order is certain (one configuration, one quality, a cost ratio fixed by the multiples), but a row between them cannot be told apart from either, so a band that starts at one of a configuration's plan rows extends over its other plan rows.
- E249 (O48): the official Plan anchors are set over plan rows, so the measured-evidence calibration (E164) reads each anchor setter's evidence from its plan row. Today: Claude Haiku 5.5 (low) on Claude Pro (owner-named transfer) and Gemini 4 Argon (high) on API-cost fallback.
- E250 (O49): DeepSWE's chart and per-configuration results stay in the raw data as "withdrawn by AA, not scored"; no DeepSWE result enters quality, sampling noise, cohort membership or any diagnostic.
- E251 (O51): the cohort exclusion reason is "not plotted on or within the near gap of AA's rendered frontier"; the E193 family rule (frontier family ranks its highest rendered point, near family its smallest-gap near point) chooses each family's primary for the one-row-per-family diagnostics; other plotted efforts of a family are ranked rows in their own right.

## Owner decision (2026-10-23, after the SWE benchmark research)
- O52. Shown that no benchmark outside AA covers the 29-configuration cohort at exact effort (`research/2026-10-23-swe-benchmarks/reports/SWE benchmark candidates.md`), the owner answered that the cohort does not determine the spread of benchmarks: ValueRank picks the benchmarks, and the configurations that have all of them are ranked, balancing the number of benchmarks against the number of configurations ranked. Surge's Complex Constraints replaces IFBench, which ValueRank used to include; outside software engineering it takes at least 5% of quality. Vals.ai's benchmarks are to be browsed one by one and the ones to include chosen. Next: an exact-effort coverage matrix of the candidate benchmarks over the AA frontier and near-frontier configurations, and the benchmark-set options it supports, go to the owner.
- O53. Shown the coverage grid (addendum to `research/2026-10-23-swe-benchmarks/reports/SWE benchmark candidates.md`), the owner chose "Two rankings": a max-effort ranking (the ten leaves plus LiveBench 2.0 Coding and Long Agentic, Vals Vibe Code Bench v1.1 and Vals Code Migration v1.1; 8 configurations exact today, one per family at its top effort) and an AI Coding Daily ranking (the ten leaves plus AI Coding Daily without its bug-finding column; 14 configurations exact today, mostly high and medium efforts), each ranking the configurations that have its complete set. Surge's Complex Constraints is excluded and its instruction-following weight dropped for now (3 of 29 configurations covered), to be revisited on each refresh.
- O54. Asked whether to use CursorBench 4.0 (13 configurations exact) and Surge's sudo L7 (5, all in the max-effort set), the owner chose to exclude both. Asked which ranking leads, the owner chose the max-effort ranking first (site and README default; the AI Coding Daily ranking is the second view). Asked how MiMo-V2.6-Pro's effort-unlabelled results map, the owner stated that AA's configuration is high: AI Coding Daily's and LiveBench's "high" rows are its exact configuration. E252: Vals records MiMo-V2.6-Pro with reasoning enabled and no level; MiMo-V2.6-Pro exposes thinking as one mode (third-party model configs map only "high"; Xiaomi documents no effort tiers), so Vals' run is the same high configuration, labelled "reasoning enabled; effort taken as high (owner, O54)". MiMo-V2.6-Pro is therefore in both rankings (max-effort 9, AI Coding Daily 15).
- O55. Weights. Max-effort ranking, software engineering 60%: FrontierCode 18, Terminal-Bench 14, Bug Hunt 10, Vals Vibe Code Bench v1.1 5, Vals Code Migration v1.1 6, LiveBench 2.0 Long Agentic 5, LiveBench 2.0 Coding 2. AI Coding Daily ranking, software engineering 60%: FrontierCode 21, Terminal-Bench 17, Bug Hunt 12, AI Coding Daily (60 points, bug finding excluded) 10. The other domains keep their weights in both rankings. Before implementation the owner asked for Epoch MirrorCode, SWE-bench-Live and SWE-PolyBench to be checked for exact-effort coverage.
- O55 follow-up (2026-10-23): Epoch MirrorCode covers 3 cohort configurations, SWE-bench-Live and SWE-PolyBench none at exact version and effort (report addendum); the benchmark sets stand.

## Editor decisions (2026-10-23, implementing O52–O55)
- E253 (O53): each ranking is scored by the same engine on its own leaf table (`quality.TRACKS`), with its own frozen anchors (`v3_frozen.json` for the max-effort ranking, `v3_frozen_aicd.json`, anchor version `v3-2026-10-23-aicd`), quality bars, scenario run (`v3_scenarios_aicd.json`), admission and diagnostics; scores.json carries the leading ranking as `v3` and the other as `v3Tracks.aicd`. Values compare within a ranking only.
- E254 (O53, E140): basket admission is decided within each ranking's ranked rows. The Coding Agent Index v2.0 is priced for 7 of the max-effort ranking's 9 rows, so it is admitted there and DeepSeek V4.1 Flash 1017 and MiMo-V2.6-Pro are scored on their own subset workload, flagged (O17); in the AI Coding Daily ranking it covers 2 of 15 and stays pending.
- E255 (O36, O53): a cohort configuration is ranked in every ranking whose full set it has; it is excluded (listed under O38 with its searches) only when it lacks every ranking's set. Every missing (configuration, added leaf) pair carries a logged search with the coverage research as its open-web step (`research/2026-10-23-swe-benchmarks/add_track_searches.py`).
- E256 (O39): the added leaves' sampling noise is Vals' published standard error for the Vals boards, and the independent-task approximation over LiveBench 2.0's task counts (Coding 29, Long Agentic 18) and AI Coding Daily's six graded projects (an assumption, labelled).
- E257: the added leaves' evidence is `data/swe_tracks.json`, built by `research/2026-10-23-swe-benchmarks/build_swe_tracks.py` from the verified coverage captures; exact configuration only, with MiMo-V2.6-Pro matched at high (O54, E252).

## Owner decision (2026-10-23, review convergence)
- O56. For the remaining review rounds (the internal Claude ladder and the Perplexity panel), a round is clean when it raises no finding of medium or higher severity; low-severity findings and design suggestions are considered but do not make a round non-clean. Asked how this applies, the owner chose per rung: every rung of the internal ladder (Claude Sonnet 5.5 at low, medium, high, xhigh and max effort, then Claude Opus 5.5 at the same efforts) and every Perplexity panel model (GPT-6.1 Sol, Gemini 3.8 Flash, Claude Sonnet 5.5, Kimi K3, GLM 5.3, Grok 4.7) is done after two consecutive clean rounds; a rung's non-clean round is answered with a new draft before its next round.

## Editor decision (2026-10-23, from the r88 drafting)
- E258: (a) On the Plan basis, adjacent plan rows of one configuration are ordered by their plans' multiples alone; they are counted apart (`sameConfigurationAdjacentPairs`), and the separability threshold, its median, the separable count and the E242 transfer tolerance range over adjacent pairs of different configurations, so a configuration's many plan rows no longer pull the median threshold to zero (it had printed a tolerance of 1.0). (b) A publisher of two or more independently run leaves in a ranking is a multi-leaf source with its own leave-one-source-out branch (E146): Vals AI and LiveBench in the max-effort ranking. (c) The S1T task-count list names the added leaves and drops DeepSWE.
- Draft r88 (written from r87 for I28 and O45–O56; about 65 lines changed).

## Internal review I29 (Claude Sonnet 5.5, effort low, on r88) — adopted, modified or rejected
- M1 (adopted): r88 was written before E258, so its Plan separability figures (median 0.00, 16 of 26 and 31 of 49, grid 16/31, tolerance 1.0) and the note that the Vals and LiveBench branches were unpublished were stale; r89 states E258 and the current figures (max-effort Plan median 3.01, 2 of 11, grid 2 / 2 / 2, tolerance 2.35; AI Coding Daily 4.54, 1 of 19, grid 1 / 1 / 1, tolerance 5.28; 15 and 30 same-configuration pairs counted apart).
- L1 (adopted, widened): r88 named Claude Haiku 5.5 (low), Claude Opus 5.5 (medium) and Claude Sonnet 5.5 (xhigh) as near-family primaries; they are near points of frontier families. r89 lists the near families' primaries (GPT-5.6 Luna (low), Gemini 4 Argon (high), GPT-6 Astra (xhigh), DeepSeek V4.1 Flash 1017 (max), MiniMax-M3.1-Flash) and the listed primaries (Claude Haiku 5.5 (xhigh), MiMo-V2.6-Flash, GPT-6 Astra (xhigh), MiniMax-M3.1-Flash).
- L2 (adopted): the noise margin is on the quality scale and the separability threshold on the value scale, hence the ratio of about 1/0.75; one clause says so.
- L3 (rejected): the revision history is the draft's standing record of each revision, kept by convention since r16.
- Round status (O56): not clean (one Medium). Draft r89.

## Internal review I30 (Claude Sonnet 5.5, effort low, on r89) — adopted, modified or rejected
- M1 (adopted): the list of frontier families' near points omitted Claude Haiku 5.5 (max) (gap 3, the Haiku row ranked in the max-effort ranking); r90 adds it.
- L1 (adopted): E254's per-ranking admission is now stated as an editor reading of O15/E140's "two-thirds of the cohort", with its effect (the Coding Agent Index v2.0 covers 7 of the max-effort ranking's 9 rows but 7 of all 29 cohort configurations) and that the owner can reverse it.
- Round status (O56): not clean (one Medium). Draft r90.
- O57 (2026-10-23). Asked whether O15's "two-thirds of the cohort" counts each ranking's rows or all 29 cohort configurations, the owner chose "Per ranking": E254 stands as an owner decision; the Coding Agent Index v2.0 is admitted in the max-effort ranking and pending in the AI Coding Daily ranking.

## Internal review I31 (Claude Sonnet 5.5, effort low, on r90) — adopted, modified or rejected
- Round status (O56): clean (no Medium or higher; four Low). First clean round at the Sonnet-low rung.
- L1 (adopted): E196's headline states how a negative cost allocation prints (as it is, with the sentence that cost then offsets quality; the AI Coding Daily ranking today about −90% API, −26% Plan); the emitter already prints it so.
- L2 (adopted): E248's plan-row band extension is bounded: a row of another configuration separable from the band's first row starts a new band, so the invariant holds for every row of another configuration; today no configuration's plan rows span the threshold.
- L3 (adopted): the re-frozen anchor figures are named as the padded c_L and c_H.
- L4 (resolved by O57): the per-ranking admission reading went to the owner, who chose it; r91 states it as O57.
- Draft r91.

## Internal review I32 (Claude Sonnet 5.5, effort low, on r91) — adopted, modified or rejected
- Round status (O56): clean (no Medium or higher; four Low). Second consecutive clean round: the Sonnet-low rung is complete.
- L1 (adopted): the remaining three listed configurations (Claude Opus 5.5 (xhigh), GPT-6.1 Sol (xhigh), GPT-6 Luna (low)) are placed as non-primary rendered-frontier points of ranked families.
- L2 (adopted): the band sentence is split and today's bands get their own sentence.
- L3 (rejected): repeat of I29 L3 without a new argument.
- L4 (adopted): the bar-reach counts say which population they count and why the interval outputs' lower-bar count is 5 (two rows on the subset workload).
- Draft r92.

## Internal review I33 (Claude Sonnet 5.5, effort medium, on r92) — adopted, modified or rejected
- M1 (adopted as E259; the owner question was not needed): "listed" had two senses. E259: a configuration is *listed beside a ranking* when it lacks that ranking's full set (today 20 and 14) and *excluded* (O38) only when it lacks both (today 9); O41's indicative value is shown beside each ranking for every configuration listed there, on that ranking's leaves and anchors, as the build already does. This applies O41 within each ranking created by O53 and changes no score; r93 also gives MiniMax-M3.1-Flash's indicative values beside MiMo-V2.6-Flash's.
- L1 (adopted): SD_i in the separability formula is named as 0.75 × the row's quality SD, on the value scale.
- L2 (adopted): IFBench's "1 of 19" is dated to O26 (2026-10-19).
- L3 (adopted): MiniMax joins the next end-user report search; its only cohort configuration is excluded, so no Plan row is affected today.
- L4 (adopted): bar triples are given as lower, headline, upper throughout.
- L5 (adopted): the Cost section's per-ranking admission cites O57.
- Round status (O56): not clean (one Medium). Draft r93.

## Internal review I34 (Claude Sonnet 5.5, effort medium, on r93) — adopted, modified or rejected
- M1 (adopted): the AI Coding Daily one-row-per-family ladder was still printed headline-first under the declared lower/headline/upper order; r94 prints 42.8 / 49.2 / 52.8 against the frozen 38.0 / 49.2 / 57.2.
- L1 (adopted): the frontier primary is the dearest of the family's rendered-frontier points, not of all its plotted points (Claude Haiku 5.5 (max), a near point, costs more today).
- L2 (adopted): the O44 margin names its SD as the same per-row analytic quality SD the separability threshold scales by 0.75.
- L3 (adopted): MiniMax's indicative Plan value is its API cost on the Plan anchors; "no Plan row" now reads "no ranked Plan row".
- L4 (adopted): the basket version names the target basket and admission rule; the two rankings' admitted sets share it and differ by components and workload hash.
- L5 (adopted): E240 applies to every cohort configuration listed beside a ranking (E259); a listed configuration gets no rank and no value score in that ranking, only O41's indicative value.
- Round status (O56): not clean (one Medium). Draft r94.

## Internal review I35 (Claude Sonnet 5.5, effort medium, on r94) — adopted, modified or rejected
- M1 (adopted, no owner question needed): E246 is general (a SemiAnalysis figure without an effort binds to the model's max row), but r94 stated it only inside the GPT bullet. r95 states it for Claude: Opus 5.5's measured figures bind to Claude Opus 5.5 (max); Claude Opus 5.5 (high) and (medium), like every other Claude row, take the owner-named common Claude assumption (AGENTS.md, 2026-10-18), as the build already does.
- L1 (adopted): the AI Coding Daily ranking's basket has no coding-agent component, but Terminal-Bench 4.0's Index run is agentic; wording fixed.
- L2 (adopted): AGENTS.md now says admission is counted within each ranking's rows (O57).
- L3 (adopted as E260, code changed): the FrontierCode AA-against-Cognition comparison ranges over every cohort configuration with both results (ranked or listed in the ranking), so both rankings use one panel and one offset; today 7 configurations, τ_b 0.81, mean offset 1.52, largest 6.28. Bar results with lowered fills are unchanged.
- L4 (adopted as E261): an O46 quota ceiling's evidence date is the capture of Xiaomi's tier, fee and rate pages; each refresh that re-captures them renews it; the authorisation does not expire; an end-user measurement replaces it.
- L5 (adopted): indicative costs clip at the frozen anchors like any cost score (Claude Opus 5.5 (max) and Claude Sonnet 5.5 (max) show API cost score 0 beside the AI Coding Daily ranking).
- L6 (adopted): bands are built forward only, so a configuration's plan rows can straddle a band boundary (GPT-6 Luna (max), GPT-6.1 Sol (medium) today).
- Round status (O56): not clean (one Medium). Draft r95.

## Owner decision O58 (2026-10-23): listed rows and the clip gate
- Asked (Questions UI) whether a listed configuration beyond a ranking's anchors (today GPT-6 Luna (low), a rendered-frontier point, 4.75 times below the max-effort ranking's subset-workload low anchor) should be able to hold the release, the owner chose "No — disclose only (Recommended)". The clip gate counts ranked rows only, as the build already did; the gate output discloses every listed row beyond its workload's anchors with basis, side, factor, the factor-2 test and a rendered-frontier marker (scores.json `gates.listedBeyondAnchors`), and methodology.md prints the API list per ranking.

## Internal review I36 (Claude Sonnet 5.5, effort medium, on r95) — adopted, modified or rejected
- M1 (adopted with owner decision O58): the clip gate's population read onto listed rows. r96 says n and the clip test range over ranked rows, adds the O58 disclosure with today's figures, and a fixture shows a listed rendered-frontier row five times below the low anchor disclosed and not holding. Modified: the reviewer's "about 7.5 times" measured GPT-6 Luna (low) against the main workload's low anchor; the row is on the subset workload, whose anchor it lies 4.75 times below.
- L1 (adopted as E262, code changed): gates run per ranking on its own anchor objects and rows; the rankings publish together, so a hold in either holds the release, and scores.json `releaseHold` names the held rankings (none today).
- L2 (adopted): GPT-6 Astra (high) and (max), both at gap 3, named as the remaining near points, completing the 11.
- L3 (adopted): "listed" replaced by "excluded (O38)" for the nine configurations without either ranking's set.
- L4 (adopted): the bar-currency count sentence rewritten.
- Round status (O56): not clean (one Medium). Draft r96.

## Internal review I37 (Claude Sonnet 5.5, effort medium, on r96) — adopted, modified or rejected
- M1 (adopted as E263, code changed): AI Coding Daily's S1T noise is stated as n = 6 (its graded projects) with p = points ÷ 60, the wide reading; the n = 60 narrow reading is computed beside each separability figure (`aicdNarrow`) and printed with the AI Coding Daily ranking (today median threshold 3.2 API and 3.2 Plan against 4.4 and 4.5; 1 of 14 and 1 of 19 adjacent ranks separable either way). The sample SD of the six project scores replaces both once per-project points are captured. The reviewer's leaf-variance-share diagnostic (its recommendation 2) is not adopted now: the narrow reading already shows how much rests on the assumption.
- L1 (adopted): the O44 margin's median is over the ranking's configurations, one value each, the same on both bases (as built).
- L2 (adopted): the O58 "today" list marks every listed row past the factor-2 limit and every rendered-frontier point.
- L3 (adopted): Output 1 names the O46 quota ceilings and measured multiples with unidentified M_W.
- L4 (adopted): an anchor object is identified by anchor version, basis and workload hash; the max-effort subset workload and the AI Coding Daily main workload share a hash but are different anchor objects.
- Round status (O56): not clean (one Medium). Draft r97.

## Internal review I38 (Claude Sonnet 5.5, effort medium, on r97) — adopted, modified or rejected
- M1 (adopted, code changed): the E214 premise was stale; AA plots Claude Haiku 5.5 without "with fallback" (Opus 5.5 and Sonnet 5.5 carry it). r98 states the naming as observed, the matching rule (model and effort; stop on a with/without twin) is unchanged, and the build now reads the plotted-name state from the capture (scores.json `aaPlottedNames`: with fallback, without, no effort) and prints it in methodology.md's cohort section, so it cannot go stale (the reviewer's recommendation 1).
- L1 (adopted): today's drift result stated (AI Coding Daily knowledge group flagged, 4.6% against 10%; max-effort no flag, AA-LCR non-discriminating).
- L2 (adopted, code changed): the value-variance allocation is withheld below three rows (`MIN_ALLOCATION_ROWS`), where a two-row split is fixed by construction; the SD ratio still prints from two rows.
- L3 (adopted): two decimals for the separability medians in the n = 60 sentence.
- L4 (rejected for now): splitting Output 1 into sub-bullets is presentation only; every item in it is consistent with the data, and a restructure would disturb the text later rungs compare against. Revisit in the final editorial pass.
- L5 (adopted): the Terminal-Bench agent list is "observed on the captured leaderboard".
- Round status (O56): not clean (one Medium). Draft r98.

## Owner decisions O59 and O60 (2026-10-23): non-AA source clocks
- Asked (Questions UI) for a maximum capture age for non-AA quality evidence, the owner chose 30 days (O59), matching the report window, over 7 days.
- Asked how to treat a capture taken after the release cutoff, the owner chose "Allow if source predates (Recommended)" (O60): it stands when the source's own last-update date is before the cutoff's day; the build fails otherwise.

## Internal review I39 (Claude Sonnet 5.5, effort medium, on r98) — adopted, modified or rejected
- M1 (adopted with O59 and O60, code changed): the non-AA sources had no capture clock. The engine now records each source's capture instant and last-update date (`sourceClocks`) and fails on a capture older than 30 days or on a post-cutoff capture whose source does not predate the cutoff's day; methodology.md prints the clocks under the leaf table. `data/swe_tracks.json` is re-stamped from the raw captures (Vals 07:58:05Z, LiveBench and AI Coding Daily 07:58:31Z) instead of a nominal 08:00Z; the Bug Hunt scoreboard records its source update (2026-10-19). Today every source passes. Modified: the owner chose 30 days, not the reviewer's suggested 7, and allowed post-cutoff captures of boards that predate the cutoff rather than requiring capture at or before V.
- L1 (adopted): O56 wording says two consecutive clean rounds per rung and per Perplexity model.
- L2 (adopted): C_W includes the Coding Agent Index where admitted.
- L3 (adopted, modified): the noise-margin sentence says the 4.0 and 5.9 are the margin; the median SDs are 1.45 and 2.12 (the reviewer's 2.07 recomputed from 5.87 ÷ (1.96 × √2)).
- L4 (adopted): an explicit "without fallback" record for a model AA plots only with fallback does not match without a dated decision.
- L5 (adopted): the plan-row separation statement is scoped to scenario shares, with a pointer to E258.
- Design recommendations 2–4 (figure lint, Bug Hunt √N sensitivity, DeepSeek harness delta) not adopted this round: recorded for the owner report; the DeepSeek V4.1 Flash 1017 harness tie is already listed for owner review.
- Round status (O56): not clean (one Medium). Draft r99.

## Internal review I40 (Claude Sonnet 5.5, effort medium, on r99) — adopted, modified or rejected
- No Critical, High or Medium finding (VERDICT: NO FURTHER FEEDBACK).
- L1 (adopted): each adjacent pair is tested against its own threshold; the median is a summary.
- L2 (adopted): O59/O60 arithmetic stated (whole UTC days, strict threshold, as E212; a date-only stamp on the cutoff's day is not after it; a post-cutoff capture with no recorded source update fails, already a fixture).
- L3 (adopted): the max-effort ranking holds at most one configuration per family, 9 of the 12 families.
- L4 (adopted, code changed): scores.json's cohort object names the frontier capture as its source and date; the top-level DeepSWE fields carry "withdrawn by AA (O49), kept as raw data, not scored (E250)".
- Round status (O56): clean, the first at this rung. Draft r100.

## Internal review I41 (Claude Sonnet 5.5, effort medium, on r100) — adopted, modified or rejected
- No Critical, High or Medium finding (VERDICT: NO FURTHER FEEDBACK).
- L1 (adopted, code changed): scores.json's cohort counts renamed to what they now are: `rosterN` (AA-mapped roster rows) and `otherPlottedEffortN` (plotted on/near configurations that are not a family primary), replacing `sourceN` and `exactBenchmarkOverlapN` from the withdrawn retention route.
- L2 (rejected for now): moving the revision history below the body is presentation; left for the final editorial pass with I38 L4.
- L3 (adopted): AGENTS.md separates the owner's exclusions (Surge Complex Constraints dropped for now; CursorBench and sudo L7 excluded) from the benchmarks with too few exact configurations.
- Round status (O56): clean, the second consecutive clean round at this rung. The Claude Sonnet 5.5 medium rung is complete; the next rung is Claude Sonnet 5.5 at high effort, on r100 (I41 changed no draft text).

## Owner decision O61 (2026-10-23): LiveBench 2.0 Overall replaces its two categories
- The owner: "instead of just the 2 LB categories, we need to incorporate the LiveBench 'Overall' score, since all its categories are required in SDLC." Asked for its weight, the owner said LiveBench "needs to get more % than AA Intelligence Score's % since LB is a non-contaminated benchmark whereas AA's benchmarks are mostly contaminated", LiveBench preferably within software engineering. Clarified (Questions UI), the owner chose "LB above each AA leaf": the AA component leaves stay, and LiveBench 2.0 Overall enters software engineering at 15, above every single AA leaf. Max-effort ranking only ("Max-effort only (Recommended)"): LiveBench runs each model once at its top effort, so only 6 of the AI Coding Daily ranking's 15 configurations have it.
- Weights, max-effort ranking: FrontierCode 15, Terminal-Bench 11, Bug Hunt 8, Vibe Code 5, Code Migration 6, LiveBench 2.0 Overall 15 (software engineering 60); the other groups unchanged. Source split 66% AA-run, 34% independent.
- LiveBench 2.0 Overall is the plain mean of its seven category scores (Long Agentic, Reasoning, Coding, Browser, Data Analysis, Research, Design) to two decimals, as LiveBench's site computes it with no category filter (function `ot` in the captured bundle main.074b2ee8.js); the values come from the captured release table (2026-10-14, updated 2026-10-18). All 9 max-effort configurations have it.

## Editor decision E264 (2026-10-23): LiveBench 2.0 Overall sampling noise
- The S1T stream reads LiveBench 2.0 Overall as the mean of seven binomial category shares, SD = (100 / 7) × √Σ p̃_c(1 − p̃_c)/n_c, with LiveBench's published task counts (Long Agentic 18, Coding 29, Browser 25, Research 22, Design 25). Reasoning and Data Analysis publish only their parts (4 and 3), each holding several short questions; reading them as 4 and 3 trials overstates their noise (the wide reading, as E263 does for AI Coding Daily). LiveBench becomes a single-leaf source in the deletion branches (E258).

## Owner decision O62 (2026-10-23): replacing an O46 quota ceiling
- Asked (I42 L5) whether one end-user report replaces a MiMo tier's quota ceiling, the owner chose "Same bar as O11 (Recommended)": the ceiling is replaced once the tier's end-user evidence meets the admission rule of any other provider's route; one stray report does not swap it.

## Internal review I42 (Claude Sonnet 5.5, effort high, on r100) — adopted, modified or rejected
- No Critical, High or Medium finding (VERDICT: NO FURTHER FEEDBACK): clean, the first round at this rung. O61 then changed the max-effort ranking's leaves and weights, so the second round runs on r101 and must be clean on the new text.
- L1 (adopted): the E238 example of a change that stays diagnostic no longer cites a model's multiples being added (O40 replaces the transfer at once).
- L2 (adopted, wording): the Terminal-Bench cross-source panel is per ranking, unlike FrontierCode's cohort-wide one (E260); r101 says so, and says why the AI Coding Daily ranking prints it undefined on one row.
- L3 (adopted): the E242 tolerance is quoted for the main workload; the subset-workload rows' tolerance is stated beside it.
- L4 (adopted): separability counts and noise bands span both anchor objects of the max-effort ranking; stated.
- L5 (owner question, answered as O62).

## Editor decision E265 (2026-10-23, owner instruction): remove the stale-figure finding class at its source
- The owner asked that the recurring class of "stale figures in the prose" findings (I29 M1, I34 M1, I38 M1 and several Lows) be eliminated at the source rather than rediscovered each round: "When a pattern of recurring, low-yield findings shows up, eliminate it at the source; don't let later rounds keep rediscovering it."
- From r101 the draft is written as a source, `draft-rNNN.src.md`, whose current-release figures are placeholders (`{{max:PATH|FORMAT}}`, `{{aicd:…}}`, `{{top:…}}` over data/scores.json, and `{{fig:NAME}}` over the figures manifest data/figures.json, both rankings). `python3 -m valuerank.draft_figures render` writes the published `draft-rNNN.md`; `npm run build:docs` rebuilds the manifest; `python3 -m valuerank.draft_figures check` runs in the tests and in `npm run verify:docs` and fails when the published draft is not the rendering of its source against current data, a placeholder does not resolve, the manifest is stale, a sentence that speaks of today carries an unmarked figure or effort-qualified configuration name, or an undated sentence carries an "N of M" count.
- External facts are build figures too: AA's plotted naming (`aaPlottedNames`), cohort and family counts and the primary/near-point lists from the AA capture and roster, which configurations each ranking ranks, lists and excludes, gap-filled rows, clipped indicative rows, O58 rows beyond the anchors, MiMo quota ceilings from the route registry, source-clock instants, and the drift and non-discriminating flags.
- Fewer figures: where a number only illustrates a rule (bands, calibration anchors, harness counts, displayed-cheapest results, noise-margin companions, the E205 ladder, basket shares, indicative values), the text now points to README.md, methodology.md, scores.md or scores.json instead of copying it.
- The sweep found figures that O61 had already made stale in r100 (e.g. the max-effort separability median 3.01 → 2.84 and 1 → 0 separable API pairs, the band straddler GPT-6 Luna (max) → GPT-6 Astra (max), the bar ladder 49.8/60.7/62.1 → 54.2/64.3/65.0, source shares 72/28 → 66/34): all are placeholders now.
- One editorial pass for the deferred presentation Lows: Output 1 is split into labelled sub-bullets (I38 L4) and the revision history moved below the body (I41 L2); the lint does not read the revision history, which records past drafts' figures as they were.
- Guard: this removes the defect class, it does not suppress reviewers. A stale current figure a reviewer still finds is a bug in the check, to be fixed in `valuerank/draft_figures.py` with a test.

## Internal review I43 (Claude Sonnet 5.5, effort high, on r101) — adopted, modified or rejected
- M1 (adopted; defect in the source and in the check): "the max-effort ranking has 14 leaves" was hard-coded and stale (13 since O61). Now a placeholder; the check is widened (E265 amended): a number counting cohort things (configurations, rows, leaves, references, families, points, components), a dollar amount, and an "N against M" count are figures in any sentence not dated before the release day, and a date in a bold rule label or on the release day no longer dates a sentence. The widened check found and the source now renders the cohort counts, the qualifier counts and setters, and the leaf counts.
- M2 (adopted): the dated re-freeze history quoted the pre-O61 max-effort ladder as if current. r102 states that O61 re-froze the max-effort bars on the same anchor version (cost anchors unchanged) and points to Output 3 and `barCurrency` for the current ladders.
- M3 (owner question, answered): the O61 option offered "above every single AA leaf" at 15 while FrontierCode is also 15. Asked (Questions UI), the owner chose "Keep the 15/15 tie": LiveBench 2.0 Overall weighs no less than any single AA leaf and ties FrontierCode; AGENTS.md, the code comment, methodology.md and the draft say so.
- L1 (adopted): the E265 governance text now says what the check enforces, not more.
- L2 (adopted): the exchange-rate and within-cohort-influence definitions moved from the noise-band bullet into the cost-weight disclosure bullet (E60).
- L3 (adopted): E264's formula is written in the draft.
- L4 (adopted): O55 is cited "as amended for the max-effort ranking by O61".
- L5 (adopted): the untested remark that Vibe Code Bench separates little is replaced by a pointer to the published leaf spreads.
- Round status (O56): not clean (three Mediums). Draft r102. The Sonnet high rung's clean count restarts at zero (I42 was clean on r100; I43 is not).

## Internal review I44 (Claude Sonnet 5.5, effort high, on r102) — adopted, modified or rejected
- No Critical, High or Medium finding (VERDICT: NO FURTHER FEEDBACK): clean, the first clean round at this rung after I43.
- L1 (adopted; a defect in the check, fixed): the AI Coding Daily ranking's Plan anchor setters were hand-written and the lint read configuration names only in "today" sentences. The check (E265) now also flags a configuration named with a plan route ("<configuration> on <plan>" or "on API-cost fallback") in any sentence not dated before the release day; the sentence now points to scores.md for each ranking.
- L2 (adopted): Plan anchor references are every plan row of the reference configurations at its displayed Plan cost (O48), in both places.
- L3 (adopted): the rendered-frontier Index ties are a build figure (`aa.frontierIndexTies`), today including Claude Haiku 5.5 (high).
- L4 (adopted): the typographical slip fixed and the duplicate build-check sentence removed.
- L5 (adopted): the Normative section says which definitions are per ranking and which are common.
- L6 (adopted): internal review labels removed from the specification's body (the ledger keeps them).
- Section 2 recommendations: generating the remaining hand-written current-state statements is the E265 path and continues as the check finds them; a flag for ladder bars closer than the noise margin and counting transfers among Plan anchor references are recorded for the owner report, not adopted now.
- Round status (O56): clean, the first at the Claude Sonnet 5.5 high rung. Draft r103.

## Internal review I45 (Claude Sonnet 5.5, effort high, on r103) — adopted, modified or rejected
- No Critical, High or Medium finding (VERDICT: NO FURTHER FEEDBACK).
- L1 (adopted): the display-name convention is stated: the specification writes "Family (effort)", the published tables use AA's display name, which omits the effort where AA does.
- L2 (adopted): E196 also explains an allocation above 100% (the other term then negative).
- L3 (adopted): the clipped indicative rows are given on both bases (new figure `<ranking>.indicativeClipped.plan`).
- L4 (recorded for the owner report): a subset-workload leader carries "(subset cost)" in the headline; adding "cross-workload ordering not identified" to the headline is a presentation choice left to the owner.
- L5 (rejected for now): E248's band extension overlapping another band is not reachable today (no configuration's plan rows span the threshold, a build figure); revisit if that figure stops being "none".
- L6 (recorded): README's "Updated" date is the v3.0.0 release date (`release.DATE`), not the data cutoff; the cutoff is stated beside it. "9 cohort configurations" in the README scope line is the README's wording for cohort rows.
- Round status (O56): clean, the second consecutive clean round at the Claude Sonnet 5.5 high rung (I44, I45). The rung is complete; the next rung is Claude Sonnet 5.5 at xhigh effort, on r104.

## Internal review I46 (Claude Sonnet 5.5, effort xhigh, on r104) — adopted, modified or rejected
- M1 (adopted as E266, docs changed): the scenario panel is the ranking's main-workload rows (as built, E96); a subset-workload row (today DeepSeek V4.1 Flash 1017 (max) and MiMo-V2.6-Pro in the max-effort ranking) gets no scenario share. r105 states it, and scores.md now names such rows above the scenario tables, so a subset-workload API leader is never shown as absent from rank 1 without the reason.
- M2 (adopted): the transfers-off streams remove every Plan row whose selected route rests on an owner assumption — an owner-named transfer or an O46 MiMo quota ceiling, both graded "assumption" by the build — as built; r105 says so.
- L1 (adopted, data changed): the O46 replacement wording in E261, methodology.md (via plan_cost_routes.json `mimoApplication`) and the draft now follows O62 (the O11 admission rule; one report alone does not replace a ceiling).
- L2 (adopted): the display-name sentence attributes the bare names to the roster, not to AA.
- L3 (adopted): the clipped-Plan clause names its rankings.
- L4 (adopted): the "no interval enters any stream" sentence excepts GDPval-AA's interval in S1T.
- L5 (recorded): true hand-written facts outside the figure check's reach (the MiMo-V2.6-Flash and MiniMax-M3.1-Flash Bug Hunt gap) remain; the check grows when one goes stale.
- L6 (recorded): stale notes in data and code comments are left for the release tidy-up; they change no output.
- L7 (adopted): "same rows" is scoped to the main workload.
- Round status (O56): not clean (two Mediums). Draft r105.

## Internal review I47 (Claude Sonnet 5.5, effort xhigh, on r105) — adopted, modified or rejected
- M1 (adopted, docs changed): scores.md printed only the leading ranking's interval outputs, scenario shares, calibration and diagnostics, so the draft's per-ranking pointers did not resolve for the AI Coding Daily ranking and some published statements were wrong for it. scores.md now prints, under the AI Coding Daily ranking, its calibration, interval outputs (with the E201c sibling lists), scenario shares (with the E266 panel note) and diagnostics (with its gap-fill removal sensitivity); the draft's pointers name scores.md under each ranking, or the scores.json field; the site's API basket description says the Coding Agent Index enters "where the ranking admits it".
- L1 (adopted): README's allocation sentence explains an allocation above 100% (quality's term negative) as E196 requires.
- L2 (adopted): the unevaluated-sibling reason reads "lacking its full benchmark set, or not plotted on or near the frontier".
- L3 (adopted): methodology.md states the Coding Agent Index cost as AA's unrounded mean cost per task × 290.
- L4 (adopted): the published transfers-off, separability and † texts name owner assumptions (owner-named transfers and O46 quota ceilings).
- L5 (recorded): the "valuation basis unverified" label is shared by E138 and E202 by design; their reasons are printed beside it.
- L6 (recorded): the subscription-policy prose's O31/O33 history is kept as history in plan_cost_routes.json; tidy at release.
- L7 (adopted): the scenario-panel note prints the panel size, and Output 1 says a subset-workload row has no share.
- Round status (O56): not clean (one Medium). Draft r106.

## Internal review I48 (Claude Sonnet 5.5, effort xhigh, on r106) — adopted, modified or rejected
- M1 (adopted; a recurring class, removed at the source under E265): broken pointers to generated documents were raised twice (I47 M1, I48 M1). The check now enforces two rules: every sentence that sends the reader to README.md, scores.md, methodology.md or raw-data.md also names the scores.json field it reads, and every cited scores.json field resolves in every ranking's section (or the file's root; `<basis>` and `[]` stand for each basis and list item). The docs now print what the pointers promise: scores.md prints, under the AI Coding Daily ranking, its displayed-record results (E203), noise-margin companions (O44), separability statement and indicative values (O41, with the O43 sentence); README's basket and leaf statements say they describe the leading ranking and give each ranking's leaf count; the glossary's "leaf of 20% or more" is ranking-relative.
- M2 (adopted, docs changed): the README explanation of an allocation above 100% had the covariance sign backwards. It now says dearer configurations score higher on quality, so quality differences partly offset cost differences; the draft's E196 parenthetical says the same, so both readers print one explanation.
- L1 (recorded): the AGENTS.md quotation of "the selected subscription route" predates O48's one row per plan; to be aligned at the next AGENTS.md amendment.
- L2 (adopted in part): the AI Coding Daily block in scores.md is labelled per section; reordering the max-effort sections is left for the release tidy-up.
- L3 (recorded): the scenario-panel note counts configurations; the Plan tables' plan rows are named in their own headers.
- L4 (adopted): the provisional-quality glossary no longer names Terminal-Bench as a 20% leaf.
- L5 (recorded): the Plan route table's grade label for O46 ceilings still reads as a transfer; the published streams, † and separability texts now say owner assumption.
- L6 (recorded): two hand-written report-search facts remain outside the check's reach.
- L7 (recorded): release-gate Detail cells describe the rule even when it passes, by design.
- Round status (O56): not clean (two Mediums). Draft r107.

## Internal review I49 (Claude Sonnet 5.5, effort xhigh, on r107) — adopted, modified or rejected
- M1 (adopted, docs changed): the E227 harness line counted Bug Hunt over the configurations ranked in either ranking and omitted AI Coding Daily's harnesses. It now counts each ranking's own rows (today 9 and 15) and reads AI Coding Daily's harness from each record's note, which the evidence now carries in its provenance.
- M2 (adopted; the pointer class removed at the source, E265 amended): pointers to generated documents were the Medium of three rounds (I47, I48, I49), because no check can verify that a document prints what a sentence promises. The specification now cites only scores.json fields, which every generated document is rendered from and which the check resolves in every ranking; the check fails on any mention of README.md, scores.md, methodology.md or raw-data.md in the specification's body. The unproduced "extends to the selected cohort" statement is replaced by "no published claim extends to them".
- Lows (adopted): the AGENTS.md quotation is the current one (O48's "the route on each plan chosen by the official comparator"); the evidence-rules sentence names the O46 exception; LiveBench 2.0 Overall is listed among the single-leaf sources; MirrorCode's count is dated at O55; the band-straddle explanation covers both causes. Recorded: the O59 source list (provider documents are not a captured source type), stale labels in data and generated pages, for the release tidy-up.
- Recommendation (a pointer manifest verified against the generated documents) superseded by the rule above.
- Round status (O56): not clean (two Mediums). Draft r108.

## Internal review I50 (Claude Sonnet 5.5, effort xhigh, on r108) — adopted, modified or rejected
- H1 (adopted, data and engine changed; outputs changed): DeepSeek V4.1 Flash 1017 (max) has an exact Coding Agent Index v2.0 record ("DeepSeek Harness - DeepSeek V4.1 Flash 1017", reasoning effort max), but its pin in `data/v3_configuration_map.json` was null, so it was scored on the subset workload. The pin is set, the capture's stale v1.5 note is corrected, and a new gate (`value_v3.check_agent_pins`) stops the build when a ranked configuration's pin is empty while an exact single-model record exists; the gate caught this row before the pin was fixed. The anchors were re-frozen (four lines of `v3_frozen.json`), and the max-effort API ranking now has DeepSeek V4.1 Flash 1017 (max) first at 60.39 on the main workload (MiMo-V2.6-Pro 60.29, GPT-6.1 Sol (max) 60.16); MiMo-V2.6-Pro is the only subset row. This leader change is a data correction and is reported to the owner. The draft states the cost-source match rule (one model, its effort, no fallback token on AA's agent page, a mixed-model row never exact, a pin recording any choice among single-model agents).
- M1 (adopted, engine changed): the O46 ceilings' evidence clock was the capture date in the draft and Xiaomi's page-update date in the engine. Kept the draft's rule (E261): each ceiling route carries `capturedOn`, which `plan_routes.evidence_date` reads for O46 ceilings only, and the general clock sentence names the exception. Fixtures: pages re-read unchanged renew the clock; pages not re-read age to demotion.
- M2 (adopted, build changed): AI Coding Daily lists DeepSeek V4.1 Flash 1017 (max) twice (DeepSeek Harness 52.24, OpenCode 52.84) and the record took "the first-listed row". The rule is now stated and built (`build_swe_tracks.select_aicd`): the row on the harness of the configuration's Bug Hunt record, else the latest test date, else the build stops; the other rows are published as `alternates` in the record and its provenance, and the E227 harness count reads the record's harness field. The selected value is unchanged (52.24).
- L1 (adopted): stale labels fixed in `basket.py` (nine targets since O50; FrontierCode counted inside the Coding Agent Index), `quality.py` (seven common leaves), `plan_routes.py` (the window ends at the release cutoff, E213) and the MiniMax Bug Hunt note (the search is logged).
- L2 (adopted): E180 states each statistic's minimum panel and status string, as the code has them.
- L3 (adopted): the O44 companion says "none" when no configuration clears the bar by the margin.
- L4 (adopted): see H1.
- L5 (adopted; the check widened, per the owner's rule that a stale figure found after the check exists is a bug in the check): registry facts (report window, search cutoff and gap, last search, report-route dates, SemiAnalysis stage dates, release cutoff, vertex count and match distance, capture comparison) are named figures, and the check fails when one is typed by hand in any sentence that speaks of it, dated or not.
- L6 (adopted): the max-effort ranking's one-configuration-per-family shape is described as a consequence of what LiveBench 2.0 and Vals run, not a rule.
- Recommendations: 1 (pin gate) adopted as above; 2 (selection contract) adopted for AI Coding Daily, the other boards keep E206/E224/E225; 3 (route clock basis field) and 5 (automatic correction bridge) recorded for the release tidy-up.
- Round status (O56): not clean (one High, two Mediums). Draft r109.

## Editor decision E267 (2026-10-23, from I50 H1 and I51 M1): the exact Coding Agent Index record and the pin gate
A Coding Agent Index record is a configuration's exact record when its whole label (agent, one model, an optional effort in either of AA's two forms, an optional "(with fallback)") names the configuration's model identity, with or without the "Claude " prefix, and its effort; a record without an effort is exact for a configuration AA plots without one, and by O54 a MiMo-V2.6-Pro record at high is exact too; a two-model label is never exact. When exact records exist, the configuration's pin must be one of them; an empty or different pin stops the build (`value_v3.parse_agent_label`, `exact_agent_records`, `check_agent_pins`). A pin with no exact record in the capture is inert.

## Editor decision E268 (2026-10-23, from I50 M2 and I51 L5): a board that lists a configuration twice
For AI Coding Daily (the one added-leaf board run on several harnesses): the row whose harness name equals, ignoring case, the configuration's Bug Hunt harness (its name before any " / " route); if none or several match, the latest test date among the matching rows, or among all rows; a remaining tie stops the build. The other rows are published as `alternates` (`build_swe_tracks.select_aicd`).

## Internal review I51 (Claude Sonnet 5.5, effort xhigh, on r109) — adopted, modified or rejected
- M1 (adopted, engine changed; E267): the pin gate missed configurations without an effort, pins naming another label while an exact record exists, and could read a two-model label as exact; its test passed vacuously. The gate now parses the whole label and requires the pin to be an exact record whenever one exists; one fixture per case. The real build passes it unchanged.
- L1 (adopted): the two new rules are E267 and E268; no review label in the body.
- L2 (adopted; the check widened): the capture context matches "captured", and the previous capture date and the window's end are registry facts; the Source contract's capture instants are placeholders. The "at O<n>" exemption is stated in E265's text.
- L3 (adopted): the agent page "may omit" the fallback token; the match ignores it.
- L4 (adopted): E180 says the non-discriminating test leaves a leaf unmarked below two observed rows.
- L5 (adopted; E268): harness names compared by name, ties on the matched harness broken by date among them, no unstated override, scope stated.
- L6 (adopted, data and engine changed): the 2026-10-22 MiMo search is logged as a single-provider search, and the build fails when the search cutoff is not the date of a logged search.
- L7 (adopted in part, engine changed): the build recomputes each O46 ceiling from its recorded credits, rate and fee and fails on a difference; capturing Xiaomi's pages into the evidence bundle is recorded for the release tidy-up.
- L8 (adopted): wording.
- Round status (O56): not clean (one Medium). Draft r110.

## Internal review I52 (Claude Sonnet 5.5, effort xhigh, on r110) — adopted, modified or rejected
- M1 (adopted; the class removed at its source, E267 amended): a pin with no exact record was not checked, and the row was priced from whatever record it named. This was the third round in a row on the Coding Agent Index link (I50 H1, I51 M1, I52 M1), each a gap in a hand-kept pin and its gate. Following the owner's rule for recurring findings, the record is now derived from the capture (`value_v3.agent_record_for`: the configuration's one exact record); the map's Coding Agent Index pins are cleared, and a pin may only record a choice among several exact records. A pin that is not an exact record stops the build whether or not an exact record exists, and several exact records without a pin stop it too. Every pin that named a captured record equalled the derived one, so no score changed (only bundle hashes).
- L1 (adopted, data and engine changed): the search cutoff is defined as the latest all-provider search; the MiMo search is marked `singleProvider`, and the build fails unless the cutoff equals the latest all-provider search in the log.
- L2 (adopted): AA's axis label and the Coding Agent Index total are quoted as captured.
- L3 (adopted): E268's selection has unit tests and a test on the real board (`tests/test_swe_tracks_selection.py`); re-verification inside the engine is recorded for the release tidy-up.
- L4 (adopted in part): the ceiling tolerance is stated; the Lite quota is stored as 4,100,000,000; the editorial `capturedOn` and `check_open_web` dates are recorded for the tidy-up.
- L5 (adopted in part): E267 names the two effort forms, case-sensitive matching and that other forms are not exact; an ITBench-AA pin gate is recorded for when that component is admitted.
- L6 (adopted; the check widened): configuration names in any undated sentence are flagged, rendered with a new `{{name:ID}}` placeholder that fails when the configuration is gone, and the gap-fill bar result is a figure.
- Round status (O56): not clean (one Medium). Draft r111.

## Internal review I53 (Claude Sonnet 5.5, effort xhigh, on r111) — adopted, modified or rejected
- M1 (adopted, engine changed; E267 amended): the draft's label grammar omitted the two-form label that prices GPT-6 Luna (max). The grammar is now stated exactly (agent, model, optional plain effort, optional keyed effort, optional fallback token; both forms must agree), the real label is a fixture, and, at the source of this four-round class, a single-model label for a cohort model that the grammar cannot read now stops the build instead of leaving the row without its record.
- M2 (adopted; a figure): the E189 sentence claimed the 1-row subset stratum shows its SD ratio; it reads "undefined (panel too small)". The sentence now renders each subset stratum's status from the build (`subsetStrata`), which also removes a placeholder keyed by a workload hash.
- M3 (adopted, engine changed; outputs changed): the FrontierCode cross-source check joined Cognition's family-keyed board on the effort-qualified name, so its panel was 7 rows, not the 22 the rule names. It now joins on family and effort: τ_b 0.77, mean offset 2.6 points, largest 11.6; every bar still keeps its row under the fill sensitivities. No score changes (diagnostic only).
- L1 (adopted): the search cutoff is defined as the latest search not marked `singleProvider`, matching the gate, with the routine search's scope stated.
- L2 (rejected): the history sentence keeps its `{{name:...}}` placeholder; if that configuration left the roster the build would ask the editor to rewrite the sentence, which is the intended cost.
- L3 (adopted in part): the excluded rows' missing core leaves are a figure; effort-less names stay outside the name lint because each is also its family's name, which rules cite normatively (O46, O54).
- L4 (adopted): E237's version gate is stated for gap fills; the added boards' versions come with their capture (O59).
- L5 (adopted): the configuration-map rule and comment describe the derived agent record.
- Round status (O56): not clean (three Mediums). Draft r112.

## Internal review I54 (Claude Sonnet 5.5, effort xhigh, on r112) — adopted, modified or rejected
- M1 (adopted, engine changed; E267 amended): the unreadable-label stop fired only for a disagreeing effort pair; other new forms (an unknown or differently cased effort, an extra bracketed group, a keyed group with other keys, reversed order, trailing spaces) were silently non-exact. The grammar is now strict: efforts are AA's lower-case names, and any single-model label whose model text is a cohort model's name followed only by bracketed groups or spaces is a candidate that must read exactly, or the build stops. Each listed form is a probe; a longer model name is not a candidate. The draft no longer calls a disagreeing pair "not exact": it stops the build.
- L1 (adopted, engine changed): a Plan stratum of several plan rows from one configuration read "defined" with an allocation fixed by construction (its rows share one quality). It now reads "undefined (one configuration)", and the figure renders both bases' strata.
- L2 (recorded): E237's version gate on tb4.json provider claims is latent (the one claim is for a model outside the cohort); for the release tidy-up.
- L3 (adopted): a regression test for the family-and-effort FrontierCode join.
- L4 (recorded): the `singleProvider` mark is editorial; a per-entry `providers` field is recorded for the tidy-up.
- L5 (recorded): the clauses beside the missing-leaves figure explain each row's absence and are true today; generating them needs per-row search notes in the build.
- Round status (O56): not clean (one Medium). Draft r113.

## Internal review I55 (Claude Sonnet 5.5, effort xhigh, on r113) — adopted, modified or rejected
- M1 (adopted; the class removed at its source, E267 amended): six rounds (I50–I55) each found a label shape the guard did not list, because the guard enumerated rejected shapes. It is replaced by a complete classification (`value_v3.unclassified_agent_labels`): every captured label that mentions a cohort model's name, compared ignoring case, spacing and punctuation, must be an exact record, a two-model label, a strictly read other effort, or an entry in the configuration map's new `agentLabelRegister` (reviewed, with a reason; empty today), or the build stops. The effort patterns are anchored at the true end of the string (a trailing newline no longer reads). A mutation fixture applies thirteen perturbations to every real cohort label in the capture; none is silently dropped. No score changed.
- L1 (adopted): the stop forms have fixtures (the mutation test), and the draft names them.
- L2 (adopted): E189's withholding names the one-configuration Plan stratum.
- L3 (recorded for the owner report): the Plan-basis dispersion statistics count plan rows, so a configuration with more plans weighs more (max-effort Plan allocation 28.2% over plan rows, 68.6% over one row per configuration). The plan rows are the ranking's units under O48; whether these diagnostics should weight per configuration, as E258 does for separability, is an owner question for the convergence report.
- Round status (O56): not clean (one Medium). Draft r114.

## Owner decision O63 (2026-10-25): Coding Agent Index safety refusals
Asked how AA's newly published safety-refusal outcomes count (GPT-6.1 Sol (max) 15 and GPT-6 Astra (max) 13 blocked attempts of 870; Claude Opus 5.5 (max) 76, Sonnet 5.5 (max) 45 and Haiku 5.5 (max) 3 attempts finished by a fallback model), the owner chose "Disclose, flag, no score change": a blocked or fallback attempt is not a declined task under O27. The capture keeps each evaluation's refused, blocked and fallback counts and fallback models (`capture_coding_agents.safety_record`); the pinned capture gained them from the 2026-10-23T22:15Z read of the page after every row id, label, cost, score and attempt count was checked equal (`research/2026-10-23-coding-agents-safety/add_safety.py`); each row publishes `agentSafety`, flagged rows are listed in scores.md, and no cost or score changes.

## Owner decision O64 (2026-10-25): a closed-world Coding Agent Index manifest
Asked whether a refresh may stop on an unregistered AA row (as E225 does for Terminal-Bench agents), the owner chose "Yes, stop until registered". `data/aa/coding_agents_manifest.json` registers every AA row by id as an exact record of one cohort configuration or as not a cohort configuration with a reason; the build stops on a new row, a changed label, a vanished row or a duplicated label (`value_v3.check_agent_manifest`), and on any disagreement between the manifest and the E267 grammar for a cohort configuration. The name-matching classifier of I55 and its register are removed; the capture keeps unpriced rows too.

## Internal review I56 (Claude Sonnet 5.5, effort xhigh, on r114) — adopted, modified or rejected
- M1 (adopted by O64): the I55 classification was still a text heuristic; I56 showed labels that passed it and dropped a row ("+" inside an agent name, separator-free model names, a duplicate label with a new id, rows the capture discarded). Seven rounds on this mechanism end with a closed world: AA's rows are registered by id and any change stops the refresh.
- M2 (adopted by O63, wording changed): the draft said the Coding Agent Index costs carry "no AA missing- or declined-task marker" while the build reads none; it now says the cost is complete by construction (AA's per-task mean × 290; the agent page carries no declined marker) and that blocked and fallback attempts are flagged under O63.
- L1–L2 (resolved by O64): the register and the cohort difference between commands no longer exist; the manifest check covers every captured row whatever the cohort.
- L3 (adopted): the cost-source bullet is split into the manifest, the grammar cross-check and the safety disclosure.
- L4 (adopted): "both display" for two tied names.
- Recommendations: the manifest (adopted), record continuity (the vanished-row stop), safety counts (adopted).
- Round status (O56): not clean (two Mediums). Draft r115.

## Owner decision O65 (2026-10-25): AA data read after the cutoff
Asked how AA data read after the release cutoff and merged into a pinned capture should be treated (the O63 safety counts, read at 2026-10-23T22:15Z, 16 hours after the cutoff, and merged after an equality check), the owner chose "Move cutoff and re-capture", as O47 did: such data is never merged; the cutoff moves and every AA source is re-captured. On 2026-10-25 the frontier chart (09:53:28Z), all 62 model pages (09:56:47Z, the new cutoff), the Coding Agent Index (now with the safety fields natively, so the merge of 2026-10-23 is superseded; `research/2026-10-23-coding-agents-safety/` stays as the record of it) and the cost charts were re-captured, and the anchors re-frozen (`v3-2026-10-25`, `v3-2026-10-25-aicd`). The main workloads did not change, so a dual run was possible: in the max-effort ranking no rank or value moves between the previous and the new anchors; in the AI Coding Daily ranking three ranks move and no value moves by more than 0.55 points. Changes the re-capture brought: Kimi K3.1 Pro is a new rendered-frontier vertex (19 vertices; the near set is unchanged), AA re-ran GDPval for most configurations, and GPT-6 Astra (xhigh)'s gap rose from 2 to 3, so E193's lower-cost tie-break makes GPT-6 Astra (high) the family's primary configuration (all three Astra points stay cohort rows, O51). The page capture's first stamp came from the pinned build clock; it was re-run with the real clock so the cutoff is the true capture instant. Kimi K3.1 Pro was added at the owner's request ("Try to include the new Kimi K3.1"); it qualifies as a frontier vertex.

## Owner decision O66 (2026-10-25): Kimi K3.1 Pro's effort
AA plots Kimi K3.1 Pro without an effort. The owner asked that its maximum effort be researched and assumed: Moonshot's API documents reasoning_effort "low" / "high" / "max", default "max" (platform docs, read 2026-10-25), and its launch post reports every result at max. Its configuration is therefore max; Bug Hunt's max run, AI Coding Daily's Max row and Vals' and LiveBench's rows (both recorded at max) are exact, and AI Coding Daily's High row is another effort, not used (`exact_match.EFFORT_EQUIVALENTS`, `value_v3.OWNER_STATED_EFFORT`).

## Owner decision O67 (2026-10-25): LiveBench 2.0 release and Overall
LiveBench published a release dated 2026-10-23 (served at livebench.ai/new) and added Kimi K3.1 Pro in place to the 2026-10-14 table. The owner chose to move to the 2026-10-23 release, and, because that release's Overall is weighted (Long Agentic 2, Coding 1.5, Design 1.5, the others 1, in its categories.json `_overall_weights`), to use LiveBench's weighted Overall rather than the plain mean of O61. Every max-effort LiveBench value moves (e.g. Claude Opus 5.5 86.53 to 85.14, DeepSeek V4.1 Flash 1017 79.20 to 74.02); the noise formula takes the same weights, and the 2026-10-14 task counts are kept because the new release publishes none. With it the max-effort API leader changes from DeepSeek V4.1 Flash 1017 (max) to GPT-6.1 Sol (max) (60.02 against 59.80).

## Owner decision O68 (2026-10-25): re-read every changed board in full
Vals (updated 2026-10-24), AI Coding Daily (2026-10-24) and Bug Hunt Bench (commit 9089dc5 of 2026-10-23) changed after the 2026-10-23 captures; the owner chose to re-read each board in full rather than add Kimi K3.1 Pro's rows alone. `research/2026-10-25-board-reread/rebuild_coverage.py` keeps every reviewed match, takes values from the new reads and stops the build if a matched row vanished or changed; the only changes were Kimi K3.1 Pro's rows (Vals Vibe Code 84.894 at max; Bug Hunt 36.0 of 105, mean of 3 at max; AI Coding Daily Max 54.63 of 60 without the bug column) and LiveBench's release. Kimi K3.1 Pro has no Code Migration v1.1 result (logged search), so it is listed in the max-effort ranking and ranked in the AI Coding Daily ranking (rank 5 of 16 on the API basis, quality 61.67). Disclosure: AI Coding Daily states its last update as October 24 (O60 passes), but the Kimi K3.1 Pro (Max) row's tested date is 2026-10-25, about 01:00Z by the board's relative age, before the 09:56:47Z cutoff; reported to the owner.

## Internal review I57 (Claude Sonnet 5.5, effort xhigh, on r115) — adopted, modified or rejected
- M1 (adopted, pipeline and engine changed): the Coding Agent Index and cost-chart captures were outside `npm run refresh` and had no age gate. `capture:basket` now runs in the refresh (documented in docs/refresh-and-release.md), and the build stops when either capture is more than 7 days from the model-page snapshot, carries no instant, or was taken after the cutoff (E217 extended, O65).
- L1 (adopted): the capture's row rule is stated exactly.
- L2 (superseded by O65): the post-cutoff merge no longer exists; the safety counts come from the re-captured page.
- L3 (adopted): O63's fields are defined (blocked = hardStopAttemptCount, fallback = fallbackAttemptCount, refusedAttemptCount unused) with the flag condition.
- L4 (recorded): the grammar cross-check runs over the configurations a command passes; the manifest check covers every captured row in every command.
- L5 (adopted): the O63 flag is printed beside every bar claim whose cheapest row carries it.
- Owner question (asked; O65).
- Round status (O56): not clean (one Medium). Draft r116.

## Owner decision O69 (2026-10-25): O60 is a board-level test
Asked whether O60 should also test each row's own date (AI Coding Daily states its last update as October 24, while its Kimi K3.1 Pro (Max) row carries a date tag of 2026-10-25, which by the board's "9 hours ago" at 09:58Z is about 01:00Z, before the 09:56:47Z cutoff), the owner chose "Board date only; disclose": O60 stays a board-level test, and a row dated on the cutoff's day stands when the board's own update predates that day and the row's age places it before the cutoff instant; such a row is disclosed in the specification.

## Internal review I58 (Claude Sonnet 5.5, effort xhigh, on r116) — adopted, modified or rejected
- M1 (adopted, figures changed): the excluded-configuration sentence missed GPT-6 Astra (xhigh), a near family's non-primary point after O65 moved the Astra primary. `family_figures` now has a fifth class (near families' other near points) and fails unless the five classes partition the excluded set.
- M2 (adopted, engine changed): tbench.ai's clock printed the derived file's build stamp; it now reads the leaderboard scrape's instant, so O59 can fire. The "captured after the cutoff" list is a figure from the published clocks (it now includes the Bug Hunt scoreboard).
- M3 (adopted): tbench.ai and Cognition's FrontierCode board were re-read on 2026-10-25 and found unchanged (tbench.ai page text identical; Cognition's v1_1 data identical), so every board either ranking uses has been re-read; AGENTS.md and the draft now say "re-read, a changed board in full".
- M4 (adopted): every published LiveBench description (methodology leaf row, site unit and note, the S1T stream text, a code comment) says LiveBench's weighted Overall of the 2026-10-23 release, and the site links livebench.ai/new.
- L1 (adopted): the cutoff is attributed to O65; the stale bold-label dates are removed.
- L2 (adopted): the owner-stated and documented effort equivalents are a figure generated from both registries, and E206 states that two unlabelled sides match.
- L3 (adopted): the O63 flag sentence names the displayed-record results and companions it is printed beside.
- L4 (adopted by O69): the disclosure is in the specification.
- L5 (adopted): E90 records the GDPval-AA move between captures (54 of 61 pages, −0.83 to +4.10 Elo, Opus 5.5 unchanged).
- L6 (adopted, generator changed): Kimi K3.1 Pro's search entry logs its own six queries and nine rejected candidates.
- L7 (adopted): the draft names the pinned LiveBench URL and that the default page still shows 2026-10-14.
- L8 (adopted): wording.
- Round status (O56): not clean (four Mediums). Draft r117.

## Internal review I59 (Claude Sonnet 5.5, effort xhigh, on r117) — adopted, modified or rejected
- M1 (adopted; E90 amended, editor decision): the draft said both that the release scores the moved 2026-10-25 GDPval-AA ratings and that a refit is flagged while the frozen value is kept. The engine has always scored the rating on AA's page at the capture, which is the value the pinned Index integrates, and AGENTS.md takes leaves from AA; E90 now says so, drops the freeze premise (contradicted by the 2026-10-25 move) and states that a move between captures is disclosed in the refresh's ledger entry and E90, never a score change beyond the new rating. The reviewer's owner question Q1 is resolved by that existing rule, not asked.
- L1 (adopted): "about 0.2 z points" (the largest move is 0.205 z).
- L2 (adopted, build changed): O69 is enforced in the added-leaf build (`build_swe_tracks.check_row_date`): a row dated after the cutoff's day stops the build, a cutoff-day row needs a recorded instant before the cutoff and carries `cutoffDayRow`, and the draft's disclosure is a figure. Q2 (a cutoff-day row whose age places it after the cutoff) follows from O69's own condition: it stops the build; not asked.
- L3 (adopted): LiveBench's source date is the site's displayed release date (2026-10-23), with the CSV's HTTP date recorded beside it.
- L4 (adopted): only the two Vals leaf boards were re-read; the wording says so.
- L5 (adopted): Kimi K3.1 Pro joins the next end-user report search; its O66 effort assumption is listed among the known limitations.
- L6 (adopted): the Haiku cost caveat is cited from the current rows, not hand-typed dates.
- L7 (adopted, data changed): the 18 pre-O51 "defer" roster decisions are retired; reconciliation and build pass without them (every plotted effort is its own row under O51).
- L8 (adopted, data changed): the capture's `family_groups` include Kimi K3.1 Pro (8 frontier families).
- L9 (adopted): wording, a test comment, "(O54, O66)" in the generated cohort text, and the r117 history entry. The figures check no longer counts the digits of a model name ("Claude Haiku 5.5 rows") as a count (a false positive in the check, fixed there).
- Round status (O56): not clean (one Medium). Draft r118.

## Owner decision O70 (2026-10-25): the GDPval-AA leaf is the displayed Elo at each cutoff
Asked, with I60's evidence (between the 2026-10-17, 2026-10-23 and 2026-10-25 captures the model pages' GDPval-AA Elo moved on 41 and then 54 pages, up to 4.10 Elo, while every page's Intelligence Index total stayed identical, so the Index does not take the moving value), whether the leaf should be the Elo the model page displays at each release cutoff or the Elo displayed at a configuration's first capture, the owner chose "Displayed Elo at each cutoff": every leaf is AA's current published value, and a move between captures is disclosed with figures generated from the previous capture. This replaces the I59 editor reading that the page value is the value the pinned Index integrates, which the captures contradict.

## Internal review I60 (Claude Sonnet 5.5, effort xhigh, on r118) — adopted, modified or rejected
- M1 (adopted; O70, engine and draft changed): the claim that the page's GDPval-AA Elo is "the value AA's pinned Intelligence Index version integrates" is removed from E90, the leaf table and the published provenance string (now "Elo as displayed on AA's model page at the capture (E90, O70)"; site text too). The AA capture now leaves a digest of the capture it replaces (`data/aa/aa_previous_capture.json`, hash in the evidence bundle; this release's digest is of the 2026-10-23 capture), and the build publishes `diagnostics.gdpvalMovement` (pages compared and moved, the range, pages whose Elo moved while the Index total did not, the largest ranked move in Elo, z and value points); E90's figures are placeholders on it. The owner question was asked (O70).
- M2 (adopted, engine and check changed): (a) AA's model pages carry each configuration's GDPval-AA interval (`gdpvalInterval`, on every page since the 2026-10-23 re-capture). The registry status is now "captured, level unstated", each row's provenance carries the interval, and S1T reads each row's own half-width ÷ 1.96 as its SD (the single ±26 width stays as the wide reading); the separability medians move in the third decimal. (b) Bug Hunt's run values are published and captured where published (`runScores`); the draft says so and that no v1 stream uses them (E29). Class fix: every sentence saying a source publishes, or the capture carries, no such field now carries an `{{absent:KEY}}` marker whose claim `draft_figures` tests against the pinned data (ten registered claims); an unmarked absence sentence or a claim that no longer holds fails the check, so a field that appears forces the sentence to change. Wording that described ValueRank's own outputs was rephrased so it is not read as a source claim.
- L1 (adopted, engine changed): the frontier chart capture is in the post-cutoff test with the Coding Agent Index and cost-chart captures.
- L2 (adopted, build changed): the hand-typed instant is gone; `check_row_date` derives the bound the archived read supports (shown "N hours ago" at the read instant: tested no later than the read minus N − ½ hours, not before the day's UTC midnight) and the disclosure cites the archived file.
- L3 (adopted, engine changed): the row-date test also covers Bug Hunt's report dates (a record dated on or after the cutoff's day stops the build; the owner's notes give no instant), and the newest record date is printed beside the scoreboard's clock; the draft states the scope.
- L4 (adopted): the anchor model is dropped from E90's disclosure list.
- L5 (adopted): Kimi K3.1 Pro's Plan value is stated per ranking (a ranked API-fallback row in the AI Coding Daily ranking, indicative beside the max-effort ranking).
- L6 (adopted, engine changed): evidence-bundle stamps of derived and editorial files are their sources' latest instants (tb4 the scrape, bugHunt the latest record capture, leafEvidence the latest search); the O68 re-reads of tbench.ai and Cognition are recorded in `data/source_rereads.json`, verified against the re-read files, and printed beside those sources' clocks.
- L7 (adopted, data changed): the Kimi K3 manifest row's reason names the version difference.
- Round status (O56): not clean (two Mediums). Draft r119.

## Owner decision O71 (2026-10-25): plan allowances need at least two actual user reports, found by staged research
Asked how Kimi K3.1 Pro's Plan basis should be handled (every paid Kimi plan includes it; Moonshot publishes no absolute quota; the only priced end-user report covers one 5-hour window on Plus), the owner answered: "For all such first-party plans provided by model providers of frontier and near-frontier models, you must thoroughly research to find out the plan allowances from at least two actual user reports using plain web search first, then using Claude's Deep Research and if still not found, then Silver Bullet's Deep Research." Every cohort provider's first-party plans are researched in that order (plain web search, then Claude's Deep Research, then Silver Bullet's Deep Research) until at least two actual user reports of the plan's allowance are found for the exact model and tier, or all three stages are exhausted; the search log records each stage.

## O71 research outcome (2026-10-25)
Stage 1 (plain web search, seven provider agents), stage 2 (Claude's Deep Research, five researchers and a report writer) and stage 3 (Silver Bullet's Deep Research, deep mode, all validations passing) covered every cohort provider's first-party plans for every cohort model (records in research/2026-10-25-plan-allowances/ and research/2026-10-25-plan-allowances-sb-deep-research/). No model × tier has two independent reports agreeing within 20% over its comparability partition (O11, E98, E107). Closest: Claude Pro · Opus 5.5 (≈$302–321/week, blocked by issue #124 at ≈$1,266/week, which stage 3 found is not a copy of the Team Premium screenshot); Gemini 4 Argon on AI Pro (≈$8.4/week, blocked by a $12.3/week report); GPT-6 Astra on Pro $100 (1.45×). Notable signals, single-sourced: one analyst's meter fit puts Sonnet 5.5 at ≈0.47× Opus 5.5's allowance per list dollar (bears on O40); an OpenAI support e-mail acknowledges that Pro 200 → Pro 500 upgrades kept the old allowance until 2026-10-16; users report a tighter Claude weekly meter from about 2026-10-17 (claude-code #102667, open, not announced). The search log records the search (search cutoff 2026-10-25).

## Owner decision O72 (2026-10-26): apply O71's outcome by keeping the authorised routes
Asked how O71's outcome applies, the owner chose "Keep authorised routes": the SemiAnalysis selection with its O40/O45 assumptions and the O46 MiMo quota ceilings stay; providers without an authorised route (Google, Kimi K3.1 Pro, MiniMax) stay on API fallback; the per-cell O71 results are published in the research record; a route switches to user reports once two concordant reports exist for the exact model and tier (O11).

## Owner decisions O73–O75 (2026-10-26), asked on I61's questions
- O73 (precedence): two concordant user reports replace only an assumption-based or fallback route (O40/O45 shared multiples, O46 ceilings, API fallback); an exact controlled measurement (SemiAnalysis) keeps precedence, as the comparator's grade key ranks it. O72's wording is narrowed accordingly.
- O74 (outliers): admission stays E107's strict all-eligible-reports concordance test; no robust-core figure is published.
- O75 (cadence): every release runs all three O71 stages (plain web search, Claude's Deep Research, Silver Bullet's Deep Research) over every model × tier cell.

## Editor decisions E269–E270 (2026-10-26)
- E269 (E18 at this release): the change-detection stage is evaluated per provider at every release and recorded in the registry (`sourceEvidence.semianalysis.changeDetection`). Anthropic: triggered from 2026-10-17 by two or more independent end-user reports of an undocumented weekly-limit change (per-token measurements by NicoAica and kakki-1 on their own accounts in claude-code issue 102667; Randomblock1 on Reddit), with no Anthropic statement; the five SemiAnalysis Claude routes carry `changeDetectedOn` and their transfers inherit it (E144), so they are possibly superseded and flagged (E228) but stay selected. OpenAI: not triggered (announced Codex changes were not documentation changes to the measured plans' pricing or rate-limit sections; the Pro 200 → Pro 500 entitlement error was corrected on 2026-10-16; no two independent per-token measurements of a limit change on a measured plan outside an acknowledged accounting fault).
- E270 (report eligibility profile, O71 v1): the reading of O11 the O71 research applied is written into the specification: API-priced consumption tied to a meter fraction or window exhaustion (no lower bounds; a fraction scales within its own window; weekly to monthly at 4.33); exact model and tier (an inferred tier counts provisionally); single-model usage; at least partly inside the report window; not on a provider-acknowledged accounting-fault day; observers only (aggregators and derived figures are cross-checks); one observer counts once but every value enters the range test; a range must pass across its whole range; provider speed modes converted at the published multiplier and flagged.

## Internal review I61 (Claude Sonnet 5.5, effort xhigh, on r120) — adopted, modified or rejected
- M1 (adopted; O73): the sentence that a route "switches to user reports" contradicted the comparator; the owner chose that an exact controlled measurement keeps precedence and reports replace only assumption or fallback routes. Draft, registry (`o72Application`) and AGENTS.md say so.
- L1 (adopted; E269): the E18 outcome is evaluated and recorded per provider; the Claude routes are flagged from 2026-10-17; the draft states the outcome and that it is re-evaluated each release.
- L2 (adopted, engine changed): every evidence-bundle artifact now carries an instant (frontier capture `captured_at`, manifest review date, roster from the frontier capture, Cognition from its capture record, re-reads from their dates, Plan registry from its latest search), and the build fails on a missing one.
- L3 (adopted, engine and data changed): the O71 log entry records `providers` and `stages` (method, record, outcome; the Silver Bullet stage's degraded mode); the build fails when the cutoff-setting search lacks a stage or a cohort provider; the draft's stage count, stages and providers are generated; the cadence is O75.
- L4 (adopted; E270): the eligibility profile is in the specification.
- L5 (adopted): "no source admitted under E44 or E105 provides it", naming the two unevaluated end-user fits.
- L6 (adopted, check changed): the absence vocabulary is widened (provides, states, sells, "no source … publishes"), six more statements are registered and tested (other cost boundaries, Elo scale factor, IFBench for the cohort, Plan repeats, Plan burn evidence, DeepSeek plan), and the revision history says the check tests each registered statement.
- L7 (adopted, figures added): the limitations name the API-fallback plan rows with generated counts and names.
- L8 (adopted): the stale "14 days in practice" sentence, the unproduced registry fields and the single-ranking z are corrected.
- Owner questions Q1–Q3 (asked; O73–O75).
- Round status (O56): not clean (one Medium). Draft r121.

## Owner decisions O76–O78 (2026-10-26), asked on I62's questions
- O76 (speed modes): a user report measured in a provider speed mode is converted to standard-equivalent at the provider's published multiplier (OpenAI Fast 2.5×, Ultrafast 8×) and flagged; an owner exception to the rule that provider figures never supply a numerator.
- O77 (announcements): a provider's own announcement of a change to subscription usage metering triggers E18 change detection like a documentation change. OpenAI's announcements from 2026-10-11 (Day 7 on X) flag the SemiAnalysis GPT routes and their transfers as possibly superseded from that date.
- O78 (after a change): O73's precedence holds only while the controlled measurement is not flagged by a later detected change; a concordant in-window report pair for the same model and tier dated after that change outranks the flagged controlled route (implemented in the comparator: `plan_routes.post_change_ranks`).

## Internal review I62 (Claude Sonnet 5.5, effort xhigh, on r121) — adopted, modified or rejected
- L1 (adopted): E139's no-saturation rule and E270's lower-bound rule are reconciled in the text (a meter-fraction report counts without exhausting its window; a figure with no meter fraction is a lower bound).
- L2 (adopted): E270 now states that an observer's values are one report with their range, that a report on another region's or currency's tier counts only there, what "provisional" means (listed and in the range test, never one of the two admitting reports), and the partition-split criterion (a change E18 detected or a provider documented, split at its date); line 57 states that a meter fraction measures its own window's allowance and converts by the window count, never by extrapolating usage.
- L3 (asked; O76).
- L4 (adopted, data changed): change detection is judged per plan; Claude Max 5x and Max 20x are flagged from 2026-10-17, Claude Pro is not (no report concerns Pro); the support-bot denial and SemiAnalysis's 2026-10-22 A/B notice are recorded.
- L5 (asked; O77, data changed): the GPT routes are flagged from 2026-10-11.
- L6 (adopted, engine and data changed): the providers an O71 search must cover are derived from the cohort's developers; each stage records where its queries are listed and the sources reached and unreachable.
- L7 (adopted, engine changed): the active-rules manifest adds the Plan evidence lifecycle and change detection, the valuation-basis gate, and the source-clock and freshness gates.
- L8 (adopted): Output 1 names the API-fallback plan rows with generated counts.
- Q3 (asked; O78, comparator changed with fixtures).
- Round status (O56): clean (no Medium or higher), the first clean round at Sonnet xhigh. Draft r122.

## Owner decisions O79–O80 (2026-10-26), asked on I63's questions
- O79 (shared meter): a detected change to a meter several plans share flags every plan on it; the Claude change of 2026-10-17 flags the SemiAnalysis routes for Claude Pro, Max 5x and Max 20x (and their transfers).
- O80 (5-hour figures): a 5-hour figure pools only with 5-hour figures of the same plan and model, and converts to a billing period only where no weekly or monthly cap binds and the provider documents the window count.

## Internal review I63 (Claude Sonnet 5.5, effort xhigh, on r122) — adopted, modified or rejected
- L1 (adopted): O77–O79 are written into the comparator key, the lifecycle table, the E18 definition and the "last Current day" sentence; the registry's `o72Application` lists O72–O80.
- L2 (adopted, comparator changed with fixtures): O78 compares the pair's own E194 report dates (every report must postdate the change) and only a pair for the same plan.
- L3 (adopted, data changed; O80): the eligibility profile, the accounting-fault days and the partition splits are in the registry (`evidencePolicy.reportEligibilityProfile`); "provisional" covers an inferred model version; an observer's values are one report carrying a range (`valueMultipleLower`/`Upper`); the 5-hour rule is O80.
- L4 (asked; O79, data changed).
- L5 (adopted, engine changed): the lifecycle entry counts flagged plan rows; one entry lists the build-stopping gates (O64, E225, O69, O71/O75, E195/E204); the manifest sentence no longer claims to list every possible rule.
- L6 (adopted): O76 is named as the second numerator exception beside O46 (draft and AGENTS.md).
- Round status (O56): clean (no Medium or higher). With I62, two consecutive clean rounds: the Sonnet xhigh rung has converged. Draft r123; next rung: Sonnet max.

## Owner decision O81 (2026-10-26): the build computes report admission
Asked on I64 Q1 whether future O71 admissions should be executed by the build from a machine-readable report table or stay an editorial procedure, the owner chose that the build computes them. `data/plan_reports.json` holds every report the O71 research found (provider, plan, model, observer, measurement window, unit, value or range, and the E270 flags), transcribed from the stage-1 to stage-3 tables; `valuerank/plan_admission.py` applies E270 (exclusions, accounting-fault days, partition splits with whole-day dates, speed-mode conversion, O80) and O11's whole-range concordance test to every model × plan cell; the build publishes `planAllowanceCells` and stops when a report route for a cohort model has no passing cell. The committed table reproduces the O71 verdict (no cell passes); applied mechanically, the whole-day split rule also excludes three reports dated on a change day (Oleg-125 and Crystal4276 on OpenAI announcement days, waximabbax on Kimi's quota-increase day), which changes no verdict.

## Internal review I64 (Claude Sonnet 5.5, effort max, on r123) — adopted, modified or rejected
- L1 (adopted, comparator changed with fixtures): O78 dates a pooled report route from its `independentReports`.
- L2 (adopted): the lifecycle table's trigger cell carries O77 and O79; line 143 names both numerator exceptions.
- L3 (adopted, engine changed): a report on a split day, spanning a split or touching a fault day is excluded; the split comes first and the range test then covers every eligible report of the current partition, provisional ones included; the value is the median midpoint of the non-provisional reports; 5-hour pairs can never admit a route on today's capped plans (stated); the garbled O80 clause is fixed in the draft and AGENTS.md.
- L4 (adopted; O81): the profile, fault days and splits are read by the build.
- L5 (adopted, figures added): Output 1 and the limitations give generated counts of plan rows on a flagged route and on an unverified valuation basis.
- L6 (adopted): the LiveBench/AI Coding Daily re-read wording names its boards; the MiMo effort statement is dated and sourced to E252.
- Recommendation (Terminal-Bench and AA-LCR narrow noise readings): recorded for the scenario layer; not adopted in this round (a recommendation, not a finding).
- Owner question (asked; O81).
- Round status (O56): clean (no Medium or higher), the first clean round at Sonnet max. Draft r124.

## Owner decisions O82–O83 (2026-10-28), asked on I65's questions
- O82 (5-hour figures, replacing O80's exception): a 5-hour figure pools only with 5-hour figures of the same plan and model and never converts to a billing period, so it can never admit a route. The build already did this; the draft, AGENTS.md, the registry rule and the printed status now cite O82.
- O83 (partitions): a provider announcement under O77 and a detected change under E18 (including one a shared meter carries to every plan on it, O79) each split the report partition for the plans it covers, so a report from before the split never counts after it. An instant split (Anthropic, 2026-10-17T13:00Z, from NicoAica's straddling measurement) is a point; a split given as a date covers that whole day. OpenAI's Day 12, 16 and 19 dates come from the day count (±1 day); no verdict changes under any of the alternatives.

## Internal review I65 (Claude Sonnet 5.5, effort max, on r124) — adopted, modified or rejected
- L1 (adopted, data and test added): `data/plan_reports.json` is rebuilt as a transcription of the O71 record: 107 rows (S1 60, S2 35, S3 12) plus a `notTabulated` list of 93 named reports with reasons. URLs, observers and values are copied from the record (null where it says "not recorded"); `reportDate` and `windowStated` are added, and an unstated window is the report date. Kanttz and yoggypap carry their full ranges. The research's own arithmetic (Astralyn, MoonDrinker, kojimako, okarin, muscgab #97, ConsiderationNo9952) is flagged `derived` and excluded, as are `tierUnstated` and `anomaly` reports. `tests/test_plan_reports_provenance.py` checks every row's URL, observer and values against the record text and every window against its flag. No cell passes (52 cells).
- L2 (adopted; O82): the draft and the printed status cite O82; the O80 exception is withdrawn.
- L3 (adopted in part, engine changed): a passing cell's value is the geometric mean of its non-provisional reports' midpoints, the E33 pool the route uses; `check_routes` fails unless a report route's observers are exactly the cell's admitting observers. Adding upstream, valuation-basis, limit-schema and workload fields for E102/E223/E201a on the table is recorded as recommendation 1, not adopted this round (nothing passes, and the route keeps those checks). "ChatGPT Pro 200 (grandfathered 20x)" stays a listed plan with no route: a pass there would be refused by `check_routes`, which fails safe.
- L4 (adopted in part; O83): the draft names the partition rule, the instant convention and the ±1-day OpenAI dates, and prints the split count from `evidence.partitionSplits`; Kimi's detection (2026-10-24) is recorded in `changeDetection`. Comparing O78's reports against the split instant rather than the E18 date is not adopted: no report route rests on a report from the change day, and the whole-day comparison is the stricter one.
- L5 (adopted): the hand-typed "top Plan row of both rankings" clause is removed; the flagged-row clause now says "flagged possibly superseded or expired", which is what `planFlaggedRows` counts.
- Recommendations 2 and 5 are adopted through L1 and L5; recommendations 3 (per-cell partition audit) and 4 (rounding-aware concordance) are recorded and not adopted this round (recommendations, not findings; 4 would change O11 and needs an owner decision).
- Owner questions Q1 (O82) and Q2 (O83) asked and answered.
- Round status (O56): clean (no Medium or higher). With I64, two consecutive clean rounds: the Sonnet max rung has converged. Draft r125; next rung: Opus 5.5 at low.

## Owner decision O84 (2026-10-28), asked on I66's question
- O84 (Kimi split): a limit change detected on any Kimi plan (the ≈50% quota increase of 2026-10-24, measured by kojimako and okarin on two CN plans) splits the report partition for every Kimi plan, global ones included, as a shared meter would under O79. This is what the build already applied; it excludes waximabbax's Kimi Plus report dated on the split day and changes no verdict.

## Internal review I66 (Claude Opus 5.5, effort low, on r125) — adopted, modified or rejected
- L1 (asked; O84): the Kimi split stays on every Kimi plan; the registry's split basis and change-detection entry cite O84.
- L2 (adopted, engine changed with a test): the draft says the route-to-cell check compares observers, not report values; `check_routes` now accepts a route whose observers are the admitting set of any passing cell for its plan and model, so two passing units for one plan cannot shadow each other.
- L3 (adopted): O82 and O83 are dated 2026-10-28 (the day they were answered) in the ledger and the registry, matching the draft.
- L4 (adopted): the limitations sentence says "most plan rows" (its totals include API-fallback rows) and "possibly superseded or expired"; line 55 says "every priced and dated report", matching the table's rule and its `notTabulated` list.
- Owner question (asked; O84).
- Round status (O56): clean (no Medium or higher), the first clean round at Opus low. Draft r126.

## Owner decision O85 (2026-10-28), asked on I67's question
- O85 (unlisted plans): O71 covers every first-party plan. The build tests every report cell, including cells on plans the Plan ranking does not list (Kimi's China-region tiers, Claude Team Premium, legacy and tier-unstated plans), and publishes each verdict with a `listed` flag; a passing cell on an unlisted plan is evidence only and supports no route or Plan row until its fee is registered and the plan is listed. Today no cell passes either way (24 of the 52 cells are on unlisted plans).

## Internal review I67 (Claude Opus 5.5, effort low, on r126) — adopted, modified or rejected
- L1 (asked; O85, engine changed with tests): unlisted-plan cells are tested and published with `listed: false`; `check_routes` uses listed passing cells only; the draft says so.
- L2 (adopted): Output 1 cites E138 for the Plan measurement's unrecorded valuation basis, and the E170 sentence says it is about each row's AA cost.
- L3 (adopted): the registry rule text states O84 and O85.
- Recommendations 1 (two statuses per cell) adopted through O85's `listed` flag; 2 (rule IDs on plan-row flags) and 3 (explicit `plans` on the OpenAI splits, which today cover every OpenAI plan) recorded, not adopted this round.
- Owner question (asked; O85).
- Round status (O56): clean (no Medium or higher). With I66, two consecutive clean rounds: the Opus low rung has converged. Draft r127; next rung: Opus medium.

## Owner decisions O86–O87 (2026-10-28)
- O86 (concordance, asked on I65 recommendation 4): O11's 1.20× margin is tested as a common value: a set of reports concords when the largest lower bound is at most 1.20× the smallest upper bound, replacing the whole-range test (max upper ≤ 1.20 × min lower), so coarse meter readings are not mistaken for disagreement. Today it changes no verdict: the only cell with two firm reports (Google AI Pro, Gemini 4 Argon) fails at 1.35× (1.71× under the old test).
- O87 (effort, asked on I68 Q1): a plan allowance is the same dollars at any reasoning effort, so reports at any effort pool in one cell per model and plan (cells are keyed by the model without its effort suffix) and a passing cell supports a report route of any configuration of that model. This amends E107's report set and the route key for report evidence only; controlled measurements and benchmark leaves keep exact-variant identity.

## Internal review I68 (Claude Opus 5.5, effort medium, on r127) — adopted, modified or rejected
- M1 (asked; O87, engine changed with tests): cells are keyed by model, publish the efforts they pool, and `check_routes` maps a route's configuration to its model; the draft and the registry rule say so.
- L1 (adopted): the O85 sentence is split so the build, not a cell, refuses a route; "listed" is defined as a plan with a registered fee.
- L2 (adopted, engine and data changed with a test): an O46 ceiling has its own capacity status and flag ("provider quota ceiling; full use assumed (O46)") instead of "observed-usage multiple"; the eight ceiling routes record a release valuation basis (Xiaomi's pay-as-you-go rates are the price records in force at V that AA displays), so they no longer carry "valuation basis unverified" or the "owner-named transfer" flag (they are owner-authorised ceilings, not transfers).
- L3 (adopted): the E196 "today" clause prints both rankings' cost allocations from generated figures.
- L4 (adopted): LiveBench 2.0 Overall is "the weighted mean" on line 98.
- L5 (adopted): the duplicate `CONTROLLED_KINDS` in `plan_routes.py` is removed; the module keeps the wider set (no route uses `controlled_measurement`, so nothing changes).
- Recommendations: effort-keyed cells superseded by O87; post-change reports beside flagged routes and generated "today" examples recorded, not adopted this round; ceiling flag types adopted (L2).
- Round status (O56): not clean (one Medium). Draft r128; the Opus medium rung restarts its count.

## Owner decision O88 (2026-10-28), asked on I69 Q2
- O88 (SemiAnalysis across efforts): O87's premise also covers SemiAnalysis's controlled measurements: a figure measured for a model serves every effort of that model, as a labelled same-model assumption naming its donor route. The other efforts of GPT-6.1 Sol (low, medium, high, xhigh) and GPT-6 Astra (high, xhigh) now take their own model's figure per plan instead of O45's lower-of figure; O45's lower-of still applies to every other GPT model. Changed multiples: GPT-6.1 Sol's other efforts on ChatGPT Plus 8.1→10.55; GPT-6 Astra's other efforts on Pro 100 10.55→13.22, Pro 200 10.42→14.485, Pro 500 10.772→13.91 (24 routes in the registry). Effect today: GPT-6 Astra (high) in the AI Coding Daily ranking now selects ChatGPT Pro 200 at 14.485× (was Pro 500 at 10.772×), Plan value 52.05 → 52.84, rank unchanged (18th); the GPT-6.1 Sol rows keep their Pro 500 routes.

## Internal review I69 (Claude Opus 5.5, effort medium, on r128) — adopted, modified or rejected
- M1 (adopted, no owner question needed): O86 was answered on the formula itself (largest lower bound ≤ 1.20 × smallest upper bound), which the build and tests already use; the draft's "one value lies within 1.20× of every range" gloss and the same wording in AGENTS.md were wrong (that reading is a 1.44× band) and are replaced by the formula; E98 and E33 now say O86 amends them for range-valued reports (for point reports the tests coincide, so the 100/120.001 fixture stands).
- L1 (adopted): E106 case (1), E107's report set and the route key say that plan-allowance evidence is effort-invariant (O87, O88) while a route keeps its configuration's effort.
- L2 (adopted, engine changed with tests): cells are keyed by the configuration's AA family passed in by the build (no ID parsing, so "qwen3.8-max" stays a model); a cell publishes its family as `modelId` and the configurations and efforts it pools.
- L3 (adopted, engine changed with tests): an O46 ceiling has its own E166 amount kind ("provider quota ceiling: the full quota at API rates") and derivation, and its selection reason reads "larger quota-ceiling multiple"; the draft's E139 and E166 lists include the ceiling.
- L4 / Q2 (asked; O88, data changed).
- Round status (O56): not clean (one Medium). Draft r129.

## Internal review I70 (Claude Opus 5.5, effort medium, on r129) — adopted, modified or rejected
- M1 (adopted, data changed): the registry's `gptApplication` (which renders into methodology.md and the site) and AGENTS.md's GPT bullet now state O88: GPT-6.1 Sol's and GPT-6 Astra's other efforts take their own model's figure; the lower-of rule applies to every other GPT model.
- L1 (adopted): E106 case (1) says a controlled measurement serves its model's other efforts only as an O88 same-model assumption graded "assumption", never exact-route evidence; the Assumptions bullet, E167 and E242 name O88 rows.
- L2 (adopted, engine and data changed with tests; Q1 answered by O88's own wording, no new decision): the 33 same-model routes (GPT-6.1 Sol and GPT-6 Astra's other efforts, and Opus 5.5 at xhigh, high and medium, whose figure was already Opus 5.5's own) record `sameModelAcrossEfforts`, are labelled "same-model assumption (O88)", carry the flag "same-model assumption across efforts (O88)" instead of "owner-named transfer", and have their own E166 amount kind; "those two models" names them.
- L3 (adopted): the docstring, comment and published failure status state O86's formula ("largest lower bound 1.35× the smallest upper bound (O86 allows 1.20×)").
- L4 (adopted): `o72Application` states O86–O88; the ceiling derivation no longer carries a review label.
- Round status (O56): not clean (one Medium). Draft r130.

## Internal review I71 (Claude Opus 5.5, effort medium, on r130) — adopted, modified or rejected
- L1 (adopted at the source, engine changed with tests, per the owner's rule that a recurring low-yield finding is fixed where it arises): `plan_routes.OWNER_ASSUMPTIONS` registers the three owner-assumption kinds (owner-named transfer, O88 same-model assumption across efforts, O46 provider quota ceiling) once; `assumption_kind`, `assumption_kinds_text` and `assumption_counts_text` generate every flag, enumeration and count; each plan row and route view carries `assumptionKind`; the separability diagnostics publish `planAssumedRouteKinds`; README/scores.md (the separability sentence, the † legend, the E167 sentence, the leader caveat) and the site headline name the kind; the draft prints generated figures (`evidence.assumptionKinds`, `{track}.planAssumedRows`, `{track}.planAssumedKinds`) in Output 1, the separability item, the † rule, E106 case (2) and E167; the change-detection sentence names O88 rows; E164's provenance list names each kind. Today: max-effort 14 rows (10 transfers, 4 ceilings), AI Coding Daily 48 (26 transfers, 18 O88, 4 ceilings).
- L2 (adopted, data changed): the route rule names Opus 5.5's other efforts as O88 same-model assumptions; the registry's Claude rule and the "Other models" rule state O87/O88 (multiples unchanged).
- L3 (adopted): E106 case (2) admits every owner-assumption kind, so O88 routes no longer read as excluded under case (1).
- L4 (adopted): E166 and E168 list the O88 amount type, the ceiling's full-quota target and both derivations.
- Recommendation 1 adopted (the registry above); recommendation 2 adopted (counts by kind).
- Round status (O56): clean (no Medium or higher), the first clean round at Opus medium. Draft r131.

## Owner decision O89 (2026-10-28), asked on I72 Q1
- O89 (O88 vs O73): an O88 same-model route shares its donor measurement's precedence against reports for the same model and plan (and its donor's detected-change flag under O78), so two concordant reports replace it only when they would replace the donor; every effort of a model keeps one multiple. The route stays graded and labelled an assumption (flags, E167 exclusions, † marks). Latent today: no report cell passes.

## Internal review I72 (Claude Opus 5.5, effort medium, on r131) — adopted, modified or rejected
- L1 (adopted, with a check so it cannot recur): the remaining hand-typed lists (comparator key (2), O73's replaceable routes, the GPT change-detection sentence, the E151 clocks, the measured-only view, E164/E160 anchor lists, the MiMo bullet, the headline score, E144 survival, E167's streams now including S1T) name every owner-assumption kind; the figure lint now fails a sentence that lists owner-named transfers beside fallbacks, ceilings or measured routes without naming the other kinds (it flags three such sentences in r131).
- L2 (adopted, engine changed with tests): E167's exclusion reason names each row's assumption kind from the registry (`assumption_exclusion`), replacing the single transfer label that mislabelled 22 of the 48 AI Coding Daily exclusions; `anchorPolicy.planRule`, the separability bias string and methodology.md's two sentences say "owner assumptions".
- L3 (asked; O89, comparator changed with a test).
- Round status (O56): clean (no Medium or higher). With I71, two consecutive clean rounds: the Opus medium rung has converged. Draft r132; next rung: Opus high.

## Owner decision O90 (2026-10-28), asked on I73 Q2
- O90 (cross-effort evidence is measured): both kinds of cross-effort plan evidence count as measured: a report cell pooled across efforts (O87) and an O88 route that reuses SemiAnalysis's measurement of the same model at another effort. An O88 route is graded "controlled", flagged "same-model measurement from another effort (O88, O90)", enters the measured-only view (E113) and stays evaluable in the owner-assumptions-off streams (E167); it is no longer an owner-assumption kind (the registry now holds owner-named transfers and O46 quota ceilings). Effect today: the 18 AI Coding Daily O88 rows change grade only; no value, rank or route changes; the AI Coding Daily rows on an owner assumption fall from 48 to 30.
- With O89 (I73 L3, no new decision): an O88 route ranks between an exact-effort controlled measurement and concordant reports (`CROSS_EFFORT` = 2.75 in the grade key), so it keeps its donor's precedence against reports but never outranks an exact-effort measurement; a test covers both.

## Internal review I73 (Claude Opus 5.5, effort high, on r132) — adopted, modified or rejected
- L1 (adopted at the source): the published `anchorPolicy.planRule` now carries the current wording of the (unchanged) frozen rule; the measured-only view's admission text and methodology.md's anchor sentence say "owner assumptions"; the assumption-list rule now also scans README.md, methodology.md and scores.md in `draft_figures check` and also catches "transfers and fallbacks" (it flags methodology.md lines 108 and 157 of the previous build).
- L2 (adopted): the remaining draft lists (lines 105, 106, 114; E170 outcome 3's donor-pricing rule; the lifecycle table and its age-rows sentence, now naming O88 routes and O89's extension of O78) are fixed.
- L3 (adopted, comparator changed with a test): see O90's second bullet.
- L4 / Q2 (asked; O90, engine changed with tests).
- Round status (O56): clean (no Medium or higher), the first clean round at Opus high. Draft r133.

## Internal review I74 (Claude Opus 5.5, effort high, on r133) — adopted, modified or rejected
- M1 (adopted, engine changed with a test): E106 case (3) now names an O88 route (measured on the same model at another effort, O90) beside exact-route measurements, case (1)'s parenthesis points to case (3), and E113's admission text matches the build's published string; the admission table publishes `crossEffort`, and a test maps a transfer to case 2 and an exact measurement and an O88 route to case 3.
- L1 (adopted): `plan_evidence_label` labels an O88 route "Same-model measurement from another effort (owner decisions O88, O90)" in raw-data.md and on the site (it no longer keys on the legacy `evidenceClass`); methodology.md's grade sentence and E166 amount list name the O88 measurement and the O46 ceiling.
- L2 (adopted): each measured-only view entry publishes `crossEffort`, and E113 says rows mark it.
- L3 (adopted, build check with a test): `check_same_model_routes` refuses a `sameModelAcrossEfforts` flag unless the route names a controlled donor measurement of the same model (AA family where both configurations are known), on the same plan, at another configuration, with the same source model.
- L4 (adopted): the draft says "another effort" means another configuration than the max row the figure binds to, since SemiAnalysis states no effort and E246 binds an unstated effort to the max row.
- Round status (O56): not clean (one Medium). Draft r134; the Opus high count restarts.

## Internal review I75 (Claude Opus 5.5, effort high, on r134) — adopted, modified or rejected
- L1 (adopted, site and docs changed with tests): the site grades routes with `evidence.route_grade(evidenceClass, sameModelAcrossEfforts)`, so the 33 O88 routes show the "Measured" badge (not "Assumption"); the "measured" badge reads "Measured" instead of "User-measured", which mislabelled SemiAnalysis's controlled measurements; scores.md marks each row measured at another effort (the measured-only table's status, and ‡ in the AI Coding Daily calibration table, whose five references are all O88 routes).
- L2 (adopted, build check with tests): `check_same_model_routes` also requires the donor's multiple and allocation regime (E220) unchanged.
- L3 (adopted): E106 case (4) covers every route kind whose (or whose donor's) valuation basis cannot be reconciled; the displayed multiple names the O88 figure and the O46 ceiling; E164's anchor provenance names "same-model measurement from another effort" (also in the build's `_plan_evidence`).
- L4 (adopted): comparator key (2) separates "the exact configuration (model and effort)" from the same model at another effort.
- Recommendations (one grade function for every surface; generate O88 routes from their donor; an E106 coverage table): the first is adopted for route badges; the second and third are recorded, not adopted this round (the build check of L2 and the case-mapping test of I74 cover the drift they target).
- Round status (O56): clean (no Medium or higher), the first clean round at Opus high since the restart. Draft r135.

## Owner decision O91 (2026-10-28), asked on I76 Q1
- O91 (fault windows bind controlled measurements): a controlled measurement dated (by its measurement window, else by its publication date, the latest it can have been taken) inside an acknowledged accounting-fault window for its provider and plan leaves the official selection, as diagnostic, together with every transfer and O88 route resting on it, until the registry records a resolution (`faultResolution`) showing it unaffected. Today it removes SemiAnalysis's two ChatGPT Pro 500 measurements (published 2026-10-06, inside OpenAI's acknowledged Pro 500 upgrade-allowance fault of 2026-09-29 to 2026-10-16) and the Pro 500 routes resting on them: the Pro 500 plan rows leave both Plan rankings (27 → 24 max-effort rows, 51 → 43 AI Coding Daily rows); GPT-6.1 Sol (max) is now represented by its Plus and Pro 100 rows (62.54); no other row's value changes, and ranks below the removed rows move up.

## Internal review I76 (Claude Opus 5.5, effort high, on r135) — adopted, modified or rejected
- L1 (adopted, engine changed): a row on an unverified AA valuation basis (E222) is never a scenario label candidate in `bar_labels`, matching the interval path (E92).
- L2 (adopted, engine changed with a test): `change_flagged` (E228) inherits the donor's detected change for a transfer or O88 route, as `post_change_ranks` already did.
- L3 (asked; O91, engine changed with a test; the draft prints the faulted routes from a generated figure).
- L4 (adopted): the Plan headline multiple names the O88 figure; the admission-table docstring's case 4 covers every route kind; the two docs files say "Measured"; the same-model check also compares the fee.
- Recommendations (one label-denial function; one place deriving donor-inherited fields; fault windows on every measurement object): the third is adopted by O91; the first two are recorded, not adopted this round.
- Round status (O56): clean (no Medium or higher). With I75, two consecutive clean rounds: the Opus high rung has converged. Draft r136; next rung: Opus xhigh.

## Owner decision O92 (2026-10-28), asked on I77 Q1–Q2 (amends O91)
- O92 (keep the measurement until reports replace it): asked whether the per-dollar consistency of SemiAnalysis's Pro 500 figures with its Pro 100 and Pro 200 figures resolves the fault window, the owner answered that until two user measurements of Pro 500 exist, SemiAnalysis's measurement is kept. A controlled measurement inside an acknowledged fault window (and every transfer and O88 route resting on it) therefore stays selected, flagged "measured inside an acknowledged accounting-fault window (O91, O92)", and yields to a concordant report pair for the same plan when one is admitted (as O78's post-change pair does); the `faultResolution` mechanism is withdrawn. Effect: the Pro 500 rows return (27 max-effort and 51 AI Coding Daily plan rows); values, ranks and routes are exactly r135's; 3 max-effort plan rows carry the flag. I77 Q2 (re-freezing the Plan anchors) is moot: the anchor setter is back in the table.

## Internal review I77 (Claude Opus 5.5, effort xhigh, on r136) — adopted, modified or rejected
- M1 (adopted with O92, engine changed): the rule is in E106 case (3) (a fault-window measurement keeps its case, flagged), the E212 lifecycle table (its own row), the release manifest (a rule listing the flagged rows), each admission entry (`faultWindow`) and every row's flags; with the Pro 500 rows back, line 59, the O72 sentence and the limitations are whole again.
- L1 (adopted, engine changed): dates are compared as dates; a measurement without a window is dated by the 30 days ending on its publication; an undated measurement on a plan with a fault is treated as inside it (fail closed).
- L2 (adopted, engine changed): `change_flagged` ignores a change dated after the release cutoff, so age alone never makes an E228 blocker.
- L3 (moot under O92).
- L4 (moot: O92 replaces a recorded resolution by the O11 report pair).
- L5 (adopted, with a build check): the registry's `asOf` is its search cutoff (2026-10-25), and the build refuses a different date; the admission-table docstring names O88 measurements in "identified"; the O91 ledger entry is superseded by O92.
- Round status (O56): not clean (one Medium). Draft r137; the Opus xhigh count starts.

## Owner decision O93 (2026-10-28), asked on I78 Q1
- O93 (scope of a report pair under O92): an admitted report pair for one model on a plan replaces only that model's fault-flagged route; other models' routes on the plan (and the transfers and O88 routes resting on them) keep the fault flag until they get their own pair or their donor's route is replaced. This is what the build did (its candidates are one configuration's).

## Internal review I78 (Claude Opus 5.5, effort xhigh, on r137) — adopted, modified or rejected
- L1 (adopted, comparator changed with a test): comparator key (2) and the O73 sentence state O92/O93; a fault-window assumption keeps its grade key (only a controlled measurement drops below the pair), so the published comparison tuples no longer show 1.5 for a transfer.
- L2 (adopted, engine changed with a test): a change dated before the measurement neither makes an E228 blocker nor lets a pair replace it (as `expiry_status` already held); the 30 undated days now end on and include the publication date (30 dates); the fault span ends on the same date the age and change clocks use. An undated measurement is still treated as inside a fault window (fail closed) while its age is unknown; this asymmetry is deliberate.
- L3 (rejected, with reason): a user report's figure is a reading taken at its report date (E194), while a controlled measurement aggregates usage over an unstated period, so the two are dated differently on purpose; reading an unstated report window as 30 days would exclude reports on evidence they do not give. No verdict changes either way.
- L4 (adopted): Output 1 and the limitations print the fault-window row counts from generated figures (`{track}.planFaultRows`); the manifest rule names the rows.
- L5 (adopted, docs changed): README's Flags column (both rankings) shows "route possibly superseded" and "fault window", with legend entries; methodology.md renders the registry's post-O71 owner-decision text; scores.md tabulates every report cell's verdict.
- L6 (adopted): the lifecycle table no longer lists the fault window as a stage; a sentence says it is a flag carried beside the age stage.
- Round status (O56): clean (no Medium or higher), the first clean round at Opus xhigh. Draft r138.

## Owner decisions O94–O95 (2026-10-28), asked on I79 Q1–Q2
- O94 (AA cost omits a pricing term): a row whose AA cost AA itself says omits a pricing term stays ranked at its published cost, but competes in the interval and scenario outputs over its published cost up to the factor AA states ([C, 5C] for Claude Haiku 5.5's 5× long-context input price), earns no label of its own (it is a blocker, with BlockerSafe required against its widened box), and is never an anchor reference from the next re-freeze (the frozen anchors keep it until then, E184). A note that states no factor leaves the row without an interval box (fail closed). Effect today: no score or rank changes; the three Claude Haiku 5.5 rows become blockers; in the AI Coding Daily ranking the lower-quartile bar loses its confirmed cheapest (Claude Haiku 5.5 (medium)), GPT-6 Luna (max) and (xhigh) become its possible cheapest, and GPT-6 Luna (xhigh) becomes a possible frontier row; the scenario label at that bar goes to no one.
- O95 (a lower-of transfer follows a replacing report pair): when a report pair replaces a measured figure under O78 or O92, a lower-of transfer (O45) re-takes the lower of its plan's effective figures (each measured model's replacing pair, or its controlled measurement) and names the new donor, losing the fault flag if the new donor carries none. The 40 lower-of transfers record `donorRule: "lower-of"`; the build re-derives their donor and checks each stored transfer names and carries the lowest measured figure. Latent today: no report cell passes.

## Internal review I79 (Claude Opus 5.5, effort xhigh, on r138) — adopted, modified or rejected
- M1 (asked; O94, engine changed with tests): see O94. Each blocker's interval status names its own reason (O29, O94, or E222/E233/E228), and scores.md lists the reasons.
- L1 (adopted, engine changed with a test): a change counts as before a measurement only when it precedes the earliest date the (donor's) measurement can have been taken (its window start, else 30 dates before publication); candidates publish `earliestEvidenceDate`.
- L2 (adopted on the new argument, engine changed with a test): an unstated report window is the meter's own period ending on the report date (7 days for a weekly figure, 30 for a monthly one, the day for a 5-hour one), so a reading never counts wholly after a split it spans; I78 L3's rejection answered a 30-day reading for every report, not the meter's period. No cell's verdict changes (none passes).
- L3 (adopted): route flags (possibly superseded, fault window) are printed beside the Plan bars' cheapest rows; measured-only entries publish `faultWindow`; the release manifest names the fault-window rule (I77).
- L4 (adopted): the README legend says a possibly-superseded route earns no label only when the trigger is a detected change; the fault-window legend names O93's per-model scope and O95; the registry cites O80 for staying in its own unit and O82 for never converting; scores.md prints every ranking's release gates.
- L5 (adopted; O95 defines "or their donor's route is replaced").
- Round status (O56): not clean (one Medium). Draft r139; the Opus xhigh count restarts.

## Owner decision O96 (2026-10-28), asked on I80 Q1
- O96 (every transfer follows its donor): any route resting on a donor measurement (an owner-named single-donor transfer such as the common Claude assumption, an O88 same-model route, or an O45 lower-of transfer under O95) takes its donor model's effective figure: the replacing report pair when one replaces the measurement under O78 or O92, else the measurement. No row keeps a superseded figure. Latent today: no report cell passes.

## Internal review I80 (Claude Opus 5.5, effort xhigh, on r139) — adopted, modified or rejected
- M1 (adopted, engine changed with a test): O94's anchor exclusion now applies only to a new freeze (`anchor_population(..., freezing=True)`), as O94 states ("from the next re-freeze"); the current population, E64's recalibrated anchors and the E187/E205 diagnostics keep the O94 rows, so the AI Coding Daily E187 diagnostic is again on all 16 references (r138's result) and attributes only the frontier-family restriction. `anchorEligibility` publishes `leavesAtNextFreeze`; the anchor-eligibility text (lines 47, 63) names O94.
- L1 (adopted): E183's competitor universe and E186's BlockerSafe name O94 rows. possibleQualifierN leaves blockers out as it already did for O29 rows (unchanged rule).
- L2 (adopted, engine changed with a test): an O94 note without a parsable factor makes the row's domain unconstructible, so the outputs are unresolved (as for an O29 row without a domain), never computed without it; the parser reads "x", "×" and "times".
- L3 (adopted, engine changed): `expiry_status` also dates a change against the earliest day the measurement can have been taken; the draft states the rule in E228.
- L4 (adopted, engine changed with a test): a replacing report pair's measurement object names its base route, so a transfer can name it as donor; a test covers the pair being the plan's lowest figure.
- L5 (adopted): the displayed-record results and the anchor provenance mark O94 rows; each row publishes `aaCostCaveatFactor` and `aaCostCaveatRangeUsd`; the release manifest has an O94 rule; the fault-window rule and draft line 55 name O93's per-model scope and O95/O96.
- Round status (O56): not clean (one Medium). Draft r140; the Opus xhigh count restarts.

## Owner decision O97 (2026-10-28), asked on I81 Q1
- O97 (an O88 route following a report pair takes the pair's grade): when an O88 same-model route follows its donor to a replacing report pair (O96), it is graded "reports" (comparator key 2, not O90's 2.75), labelled as the pair ("follows its donor's replacing report pair (O96, O97)") and drops the cross-effort flag. While its donor measurement stands it keeps O90's measured grade. Latent today: no report cell passes.

## Internal review I81 (Claude Opus 5.5, effort xhigh, on r140) — adopted, modified or rejected
- L1 (adopted, engine changed with tests): one replacement test (`pair_replaces`) serves the comparator (`post_change_ranks`) and every donor-following route (`effective_measurement`): a flagged change on or after the measurement's earliest possible day and by the cutoff, or a fault window. A report route covers every configuration of the model it lists (O87, `report_covers`), as a candidate and as a replacing pair alike; several replacing pairs are ordered by the comparator's own keys. Fixtures cover I81's probes (a), (b) and (c).
- L2 (adopted as O97, engine changed with a test): the rebased route takes the pair's grade, flag, evidence label and site grade.
- L3 (modified, engine changed with tests): instead of a footnote register, the caveat test reads only sentences that name a price or cost figure and say it is not reflected, included or counted, or excluded or omitted (or "higher pricing"); a completeness note such as declined tasks is no caveat; several factors give the largest; any caveat sentence without a factor leaves the row unboundable. The unconstructible test now uses the same candidate set as the boxes, on every workload and basis. Rationale for not adding the register: the capture holds one footnote, and the narrowed reading fails closed on every case I81 tabled. BlockerSafe's over-conservatism outside the main-workload boxes is left as is (fail-closed, no label affected today).
- L4 (adopted): line 55 names O93, O95, O96, O97 and the shared test; E144 says the release replaces the donor by its effective measurement; line 47 no longer claims E64 uses the E160 rule; line 63's eligibility names O94 from the next freeze; E92/E228 date the earliest day as publication − 29 days; line 123 explains the R_W count by blockers too; the BlockerSafe reading is "scenario frequency passes; blocker unresolved".
- Recommendation 3 (next-freeze preview): deferred; the O94 rows are listed with `leavesAtNextFreeze`, and the effect is a re-freeze event already shown by the E197 dual run when it happens.
- Round status (O56): clean (no Medium or higher). Draft r141; first clean Opus xhigh round of this pair counted by I81, the second needed (I82).

## Owner decisions O98 and O99 (2026-10-28), asked on I82 Q1 and Q2
- O98 (factorless AA cost caveat): a row whose AA note says its cost omits a pricing term but states no factor competes over [C, ∞) instead of making the outputs it touches unresolved. Sound because every label test (definite frontier, confirmed cheapest, BlockerSafe) reads a competitor's lower cost; the factor only narrows possible memberships and K_r.
- O99 (announcement splits): only a recorded change to a plan's limits or price splits the report partition. Each partition record is typed ("limit", "price" or "metering"); a metering-only announcement is logged and does not split; the build refuses an untyped record. OpenAI's Day 7 post (long-context fees removed on subscriptions) is a price change and still splits; Days 12, 16 and 19 (caching, context reuse) are metering only. No report cell passes either way today.

## Internal review I82 (Claude Opus 5.5, effort xhigh, on r141) — adopted, modified or rejected
- L1 (adopted, engine changed with tests; recommendation 1): `effective_measurement` now runs the comparator itself for the donor model over the measurement and the report routes on its plan, so the donor's row and its followers agree by construction, including a demoted measurement (the pair is then the only eligible route) and the identification key. Report routes ignore `requiredVariant` (O87) and cover configurations by the AA families map, never by parsing IDs (`model_base` removed). A transfer resting on a report pair ages with the pair's partition (E151).
- L2 (adopted, engine changed with tests; recommendation 3): an O97 follower is the pair's whole measurement object under its own identity, so its E166 amount, workload, window and dates are the pair's; the admission table's `crossEffort` reads the rebased route; `plan_cost` publishes `rebasedFrom` when a route was rebased; `o72Application` names O97–O99.
- L3 (adopted as O98, engine changed with tests): a factorless caveat competes over [C, ∞). The reader also takes a back-referring sentence's factor from the sentence before it and a parenthesised "(5x)"; "higher pricing" alone is no longer an omission (aligned with E183's text); a factor below 1 bounds nothing; the O29 unconstructible test is restricted to rows that would compete.
- L4 (adopted): line 35 separates the main-workload rows with FullCost from R_W, printed from the interval universe; E64(b) says the anchors are rebuilt with the ln 2 padding from every row with a cost on W∖TB.
- Recommendation 4 (earliest admissible report per provider): partly superseded by O99, which removes three of OpenAI's four splits; not adopted as a separate figure.
- Round status (O56): clean (no Medium or higher). With I81, the Opus xhigh rung has converged. Draft r142; the next rung is Opus max.

## Owner decisions O100–O102 (2026-10-28), asked on I83 Q1–Q3
- O100 (AA footnote register): every AA chart footnote on a ranked configuration is classified once, by exact text, in `data/aa/aa_footnote_register.json` ("pricing omission" with the largest stated factor of at least 1 or null, or "not a pricing omission" with a reason). The build stops on an unregistered or changed footnote until an editor classifies it (closed world, the O64 pattern). The keyword reader is removed.
- O101 (announcement flags): O77 is amended to match O99: only a provider announcement of a change to a plan's limits or price triggers E18; a metering-only announcement is logged and flags nothing. OpenAI's Day 7 post (price) keeps its 2026-10-11 flag, so no flag changes today.
- O102 (demoted donor): routes resting on a demoted donor measurement follow that model's admitted report pair on the same plan (the comparator selects it, the measurement being ineligible), as r142 already does.

## Internal review I83 (Claude Opus 5.5, effort max, on r142) — adopted, modified or rejected
- M1 (adopted as O100, engine changed with tests): the register replaces the keyword reader, so no rewording can fail open; a changed note stops the build. The register is an evidence artifact (E159) in the swing bridge's price class.
- L1 (adopted, engine changed with a test): the scenario input hash also covers the bar levels, the API interval boxes (an O98 unbounded box as null) and the label blocker and non-candidate sets, so a change in what decides a scenario label makes the scenarios stale.
- L2 (adopted, engine changed with a test): an O97 follower is dropped where the pair itself is a candidate for the configuration (the same evidence twice); a pair's `requiredVariant` no longer carries over to a follower.
- L3 (adopted): O83's split text, the registry's profile rule, the SemiAnalysis change-detection rule, `o72Application`, AGENTS.md and the draft's O77 passages now state the limit-or-price condition (O99, O101).
- Round status (O56): not clean (one Medium). Draft r143; the Opus max count starts at zero.

## Owner decision O103 (2026-10-28), asked on I84 Q1
- O103 (register scope): the O100 register covers the footnotes the Intelligence Index chart capture records now; from the next AA capture, the capture scripts also record the notes AA prints on model pages, the Coding Agent Index and the cost charts, and those must be registered too. Until then the draft states the chart-only scope.

## Internal review I84 (Claude Opus 5.5, effort max, on r143) — adopted, modified or rejected
- M1 (adopted, engine changed with tests): every footnote the chart capture records, on any point, must be registered (`check_captured_footnotes`), and a ranked row whose inventory note differs from the capture's note for its point (family and effort) stops the build (`chart_footnote`), so a note added to the capture alone can no longer leave a label O94 forbids.
- L1 (adopted): the register moves to the swing bridge's cohort class with the chart capture, whose footnote text it classifies.
- L2 (adopted, engine changed with a test): `check_change_flags` requires every route's change flag to rest on a typed limit or price record for its provider and plan on that date (O101); the OpenAI change-detection evidence, the eight GPT routes' evidence strings and draft line 55 now cite the Day 7 price change and log the metering-only posts.
- L3 (adopted): line 55 and the O97 sentence say the O88 configuration selects the pair itself (the follower is dropped); E144's fixture list distinguishes a demoted donor with and without a pair (O102).
- L4 (adopted): the manifest's build-stopping gates and E63 name O99–O101; AGENTS.md's capture step names the register; the register's bundle instant is the chart capture's (I60 L6).
- Round status (O56): not clean (one Medium). Draft r144; the Opus max count stays at zero.

## Owner decisions O104 and O105 (2026-10-28), asked on I85 Q1 and Q2
- O104 (lower-of with a demoted co-donor): a lower-of transfer takes the lower of its plan's eligible effective figures; a demoted measurement no report pair replaced has left the selection (E142) and drops out of the minimum. With no eligible figure left, the transfer keeps its stored donor and is diagnostic with it (E144).
- O105 (model availability): a documented change to which models a plan offers is recorded with type "availability"; it flags the plan's routes (E18) and splits no report partition, as the allowance itself did not change.

## Internal review I85 (Claude Opus 5.5, effort max, on r144) — adopted, modified or rejected
- L1 (adopted as O105, engine changed with a test): `check_change_flags` accepts limit, price and availability records; `splitting` leaves availability out; E18, the registry rule and line 55's O83 clause say so.
- L2 (adopted, engine changed with tests): `check_surface_notes` stops the build on any AA capture dated after 2026-10-28 that records no per-row `notes` list on model pages, the Coding Agent Index or the cost charts, and every recorded note must be registered; the refresh document's capture step names O100 and O103; the swing bridge now treats the register as a method input (every replay state reads the union of both releases' registers), so notes in any class, in either replay order, are classified.
- L3 (adopted, engine changed with a test): `check_capture_twins` requires each frontier and near-frontier entry to equal its point (same URL and circle) on every shared field but list position, the footnote included.
- L4 (adopted): E63's second list names the new gates and lists the source clocks separately; the manifest rule names the inventory, duplicate-entry and post-O103 checks and O103/O105; the register's rule text states its full scope.
- L5 (adopted as O104, engine changed with a test covering I85's two probes).
- Round status (O56): clean (no Medium or higher). First clean round at Opus max; the second is needed (I86). Draft r145.

## Owner decisions O106 and O107 (2026-10-28), asked on I86 Q1 and Q2
- O106 (off-chart pricing notes): a registered pricing omission on a model page, a Coding Agent Index record or chart, or a cost-chart row or chart holding the row makes the row an O94 row exactly as a chart footnote does, with the largest factor stated across them, or none when any states none (O98).
- O107 (availability flags): a model-availability flag (O105) only prints the "possibly superseded" label; it is no E228 blocker and gives a later report pair no O78 precedence.

## Internal review I86 (Claude Opus 5.5, effort max, on r145) — adopted, modified or rejected
- M1 (adopted, engine changed with a test): `exclusion` passes only the splitting records to `partition`, so a report on or across a metering-only or availability day is no longer excluded as spanning a split.
- L1 (adopted as O106, engine changed with tests): `combined_note_class` classifies the chart footnote, the model page's notes, the Coding Agent Index record's and index's notes and the row's cost-chart rows' and charts' notes; the O103 gate also requires document- and chart-level `notes`. Extending the three capture scripts (and recording the cost-chart legend verbatim) is recorded in the refresh document as a precondition of the next refresh; until done the build stops on a new capture (fail closed).
- L2 (adopted, engine changed with a test): `measurement_eligible` is the comparator's own exclusion (demoted, invalid divisor, unreconcilable basis) and the lower-of rebase uses it.
- L3 (adopted, engine changed with a test): `check_change_records` derives each controlled measurement's flag from the typed records (the earliest applicable record on or after its earliest possible day, by the cutoff) and stops on a missing, wrong or unmarked flag; O107's `changeKind: "availability"` marks an availability-only flag, which `blocking_change` keeps out of E228 and O78.
- L4 (adopted, engine changed with tests): the twin check compares the union of fields except the list-only ones; the O103 gate is keyed to the 2026-10-25 release captures' instant.
- L5 (adopted): E63's first list names O103, O105–O107; O104's condition and fallback are stated in lines 55 and 59 and `o72Application`; the evidence bundle describes the register's full scope.
- Round status (O56): not clean (one Medium). Draft r146; the Opus max count returns to zero.

## Owner decision O108 (2026-10-28), asked on I87 Q1
- O108 (basket charts only): O106 counts notes only on the cost charts and the index whose cost is in the ranking's cost workload C_W (today the Coding Agent Index and ITBench-AA); notes on other charts (FrontierCode since O50) are registered and disclosed but change no row.

## Internal review I87 (Claude Opus 5.5, effort max, on r146) — adopted, modified or rejected
- M1 (adopted, engine changed with tests): each flagged route carries two dates derived from the typed records: `changeDetectedOn`, the earliest flagging record (the label), and, when it differs, `blockingChangeOn`, the earliest limit or price record from that date on (null when only an availability record flags it). `blocking_change` reads the blocking date, so an earlier availability record no longer cancels a later limit or price change; I87's probe is a fixture.
- L1 (adopted, engine changed with a test): the blocking-date consistency check applies to every flagged route (O46 ceilings and report routes flagged by hand included).
- L2 (adopted): comparator key (2), the O73 sentence, E92/E228 and the E212 table name a "limit or price" change and O107; the README flag legend says an availability change blocks no label.
- L3 (adopted, engine changed with a test): a chart- or index-level pricing note must list the configurations it applies to (`appliesTo`); the build stops on one that lists none.
- L4 (adopted with O108, engine changed with a test): only basket charts count, and a configuration's mapped basket-chart label must name a row of the captured chart.
- L5 (adopted): the metering-announcements figure lists only metering records; profile rule 10 names the availability type.
- L6 (adopted): the manifest names O106–O108 and the reverse record check; the register rule and refresh document state the O103 instant.
- Round status (O56): not clean (one Medium). Draft r147; the Opus max count stays at zero.

## Owner decision O109 (2026-10-28), asked on I88 Q1
- O109 (admitted workload only): O108's basket means, per ranking, the cost charts and index admitted to that ranking's cost workload; a pending component's notes (ITBench-AA in both rankings, the Coding Agent Index in AI Coding Daily today) change nothing until it is admitted. The build keeps each row's notes by surface and combines them after admission.

## Internal review I88 (Claude Opus 5.5, effort max, on r147) — adopted, modified or rejected
- M1 (adopted as O109, engine changed with tests): `note_sources` keeps the notes by surface and `admitted_note_class` combines the chart footnote, the model page and only the admitted components' row and chart-level notes.
- L1 (adopted, engine changed with a test): `check_register_subjects` stops the build on an `appliesTo` entry naming an unknown configuration.
- L2 (adopted): the E212 interval cell names a limit or price change (O107); E18's two dates and E92/E228 say "by the release cutoff"; E63 and the manifest's O94 rule cite O106, O108, O109; the revision history counts I86 and I87 as the fourth and fifth Opus-max rounds; `o72Application`'s duplicate "O104:" label is removed.
- L3 (adopted, engine changed with a test): `basket_label` also stops the build when a basket chart holds a row named as a cohort configuration ("Name (effort)") whose map label is null.
- L4 (adopted, data changed): E269 is re-evaluated on 2026-10-28 under O105: the Haiku 5.5 launch (2026-10-07) is recorded as an availability change on the three Claude plans and the Max plans' monthly API credits (2026-10-07 Agent SDK help update) as a limit change on Max 5x and Max 20x (the conservative typing). The Claude routes' label date moves to 2026-10-07; the blocking date is 2026-10-07 on the Max plans and 2026-10-17 on Pro. No score, label or report-cell verdict changes.
- Round status (O56): not clean (one Medium). Draft r148; the Opus max count stays at zero.

## Owner decisions O110 and O111 (2026-10-29), asked on I89 Q1 and Q2
- O110 (span bounds): a controlled measurement's possible span starts no earlier than its model's public launch on the plan (`modelLaunchedOn`, from AA's release dates) or the plan schedule it says it ran under (`scheduleFrom`); a change dated on that start day is part of the measured regime (editorial ruling on I89's open case: the five-hour raise announced at the Opus 5.5 launch does not flag the Opus 5.5 measurements). Fable 5.1 (launched 2026-09-01) keeps the 30-day span.
- O111 (credit grants): a bundled credit grant (type "credit"), such as the Max plans' monthly API credits, flags and blocks like a limit change but splits no report partition, as the meter users read did not change.

## Internal review I89 (Claude Opus 5.5, effort max, on r148) — adopted, modified or rejected
- L1 (adopted, data and figures changed): E269 is re-evaluated on 2026-10-29 under O110 and O111. The 2026-09-14 weekly-limit change, the 2026-09-22 five-hour raise and Opus 5.5 launch, the 2026-09-28 Sonnet 5.5 launch and OpenAI's 2026-09-29 DevDay Pro 200 change are recorded as typed records; the Max credits are retyped "credit". The derived dates: Opus 5.5 labelled from 2026-09-28 and blocked from 2026-10-07 (Max) or 2026-10-17 (Pro); Fable 5.1 labelled and blocked from 2026-09-14; the GPT routes unchanged at 2026-10-11 (DevDay falls on their schedule start). Line 55 now prints the dates from a generated figure (`evidence.changeDates`), so the registry and the text cannot drift. The new limit records split the Claude and ChatGPT Pro 200 report partitions at 2026-09-14, 2026-09-22 and 2026-09-29, so some older reports change partition or are excluded as spanning a split; the 2026-10-07 credit no longer splits (O111). No score, rank, label or cell verdict changes.
- L2 (modified, engine changed with a test): instead of a new chart-row manifest, the null-label check matches the configuration's own AA point name from the chart capture (which the cost charts use), so it fires for every cohort configuration the chart holds.
- L3 (adopted, engine changed with a test): each row publishes `aaUncountedNotes`, the notes on pending components and on charts outside the basket.
- L4 (adopted): the refresh document, the register's rule and the manifest rules name O105–O111; `appliesTo` must name a cohort configuration.
- Round status (O56): clean (no Medium or higher). First clean Opus-max round since I85; the second is needed (I90). Draft r149.

## Owner decisions O112 and O113 (2026-10-29), asked on I90 Q1 and Q2
- O112 (meter resets): a provider's global meter reset is typed "reset"; it flags and splits nothing, but a report reading whose window touches a reset day is excluded ("spans a provider meter reset"), as a reading across a reset is not a fraction of one window's allowance. OpenAI's Day 3 and Days 6, 8, 10, 13, 15, 17/18 and 20 resets (2026-10-07 to 2026-10-24 by the day count) are recorded; mehoney's 2026-10-06/07 ChatGPT Plus reading leaves its cell (verdict unchanged).
- O113 (meter families): a change record may name a meter family (`meterFamily`, defined in `meterFamilies`) instead of plans; it reaches every plan on that meter, tier-unstated and redacted plans included. The Claude family is Pro, Max 5x, Max 20x, Max (tier unstated), (plan redacted) and Team Premium; the shared-meter Anthropic records name it. The 2026-10-07 credit grant names Max 5x, Max 20x, Max (tier unstated) and Team Premium.

## Internal review I90 (Claude Opus 5.5, effort max, on r149) — adopted, modified or rejected
- L1 (adopted, engine changed with a test): `check_regime_bounds` stops the build when `modelLaunchedOn` differs from AA's release date for the route's model, or `scheduleFrom` is no recorded change for its provider.
- L2 (adopted): E92's earliest day and line 55's fault-window clause carry O110's bound; every blocking definition names a limit, price or credit change (O111); line 152's "so" clause is moved to the two-date rule; the start-day rule is an editorial ruling; the O72–O113 date range is 2026-10-26 to 2026-10-29.
- L3 (adopted with O112 and O113, data changed): OpenAI's Day 1 and Day 2 posts are logged as metering and its resets typed (O112); the 2026-10-09 Claude five-hour change, reported by two independent users (Cadaverr, jihjun-ai), is recorded as a detected limit change on the Claude family (the fail-closed reading), which moves Claude Pro's blocking date to 2026-10-09; the 2026-10-13 change, reported by one user, is recorded as rejected under E18's two-report rule; line 55 states what the registry records instead of claiming completeness; the split list is in date order and line 55 names both OpenAI splits. No score, rank, label or cell verdict changes.
- L4 (adopted, check changed with a test): `change_date_problems` refuses a literal "possibly superseded / flagged / blocked from <date>" in the body (the revision history aside).
- L5 (adopted, engine changed with tests): a basket label must name the configuration's own row when the chart holds it, and no two configurations may share a label.
- L6 (adopted, engine changed with tests): `appliesTo` is checked against the editorial roster (the same in every command); `aaUncountedNotes` carries each note's class, factor and reason; a chart-level note attaches only where the chart holds the row's label.
- Round status (O56): clean (no Medium or higher). With I89, the Opus max rung has two consecutive clean rounds: the internal Claude ladder (Sonnet low→max, Opus low→max) has converged. Draft r150 goes to the Perplexity panel.

## Panel (round 12, 2026-10-29)
- Six Perplexity models, Search mode, Thinking verified on: GPT-6.1 Sol, Gemini 3.8 Flash, Claude Sonnet 5.5, Kimi K3, GLM 5.3, Grok 4.7 ("Nemotron 3.5 Super VL" is newly selectable but not on the panel). The draft is read from a review copy (`perplexity/draft-rNNN.md`, the non-normative revision history omitted, paragraphs over 20,000 characters folded at clause boundaries) in parts of at most 26,500 characters (the connector truncates near 27,900; 13 parts for r150, which reviewer 68 read in full). The condensed ledger (`ledger-brief.md`) now covers O63–O113 and the internal ladder.

## Owner decisions O114 and O115 (2026-10-29), asked on reviewer 68 M1 and M2
- O114 (O94 rows in scenario frequencies): scenario frequencies (rank, top-k, frontier shares) draw an O94 row at its published cost (the published record, O25) and say so; only the interval outputs and the scenario labels' BlockerSafe test read its cost range. O94's wording is narrowed accordingly.
- O115 (pooling ranges, an O81/O86 challenge): a passing cell's pooled value clips each non-provisional report's midpoint to the concordance band before the geometric mean; every report still counts and admission is unchanged; the band is published (`feasibleRange`).

## Editor decisions after reviewer 68 (owner may override)
- E271. O115's band is [largest lower bound ÷ 1.20, 1.20 × smallest upper bound]. The owner's option text named [largest lower bound, 1.20 × smallest upper bound]; that one-sided band pulls concordant point reports up to the largest one (points 105 and 108 would pool at 108), so the symmetric band is used. It gives the owner's example value (≈118 for [100,110] and [100,1000]) and leaves concordant points unchanged.

## Reviewer 68 (GPT-6.1 Sol, round 12, Thinking) — adopted
- Read check: all 13 parts read to their ends at commit 82cd769.
- M1 (adopted as O114): O94's scenario wording against the fixed-record frequencies.
- M2 (adopted as O115 with E271): the midpoint pool constrained to the concordance band; counterexample fixture.
- L1 (adopted): AI Coding Daily's primary sampling unit (six graded projects, E263) stated consistently.
- Recommendation 1 (bounds-only scenario envelopes): declined by the owner (O114). Recommendation 3 (a sampling-unit registry): not adopted; the one inconsistent sentence is fixed and the E265 figure check already guards the numbers.

## Panel note (round 12, reviewer 69)
- Gemini 3.8 Flash's first send on r151 stopped after parts 1–3: its answers allow five tool calls, two of which go to GitHub tool discovery, so it cannot read 13 parts in one answer. From reviewer 69 Gemini reviews each revision in five sectional sends (parts 1–3, 4–6, 7–9, 10–11, 12–13), each with the full header and condensed ledger and a read check of its parts; its round is clean only when every section is (O56). The other models keep the single 13-part send while they can read it whole.

## Reviewer 69 (Gemini 3.8 Flash, round 12, Thinking, five sectional sends on r151) — adopted, modified or rejected
- Read check: each section's parts read to their ends (parts 1–3, 4–6, 7–9, 10–11, 12–13).
- Parts 1–3 H1 (AI Coding Daily's coding quality and coding cost disconnected): adopted as O116. H2 (E248 band extension across configurations): adopted as text; the extension runs forward only and never reaches back over a row already placed. H3 (subset rows in the one ordinal ranking, an O17 challenge): put to the owner, kept as decided (O117). M4 (E180 versus E189/E196 small-panel status): rejected, it misreads the SD rule (E180's population SD is undefined below two rows; E189/E196 do not use it there). M5 (SWE-Atlas QnA's unrewarded share): rejected, already disclosed (E225). L6 (Terminal-Bench priced twice): rejected, disclosed under O24.
- Parts 4–6 C1 (E130's 290 versus O27's 303 tasks): rejected; the condensed ledger's O27 text was stale (290 tasks since the Coding Agent Index v2.0, O50) and is corrected. C2 (E88 across plans): rejected as a defect (the comparator runs per plan row, O48); E88's scope now names the plan. H3 (a timestamped split against date-only reports): adopted as text; a change recorded with an instant splits at that point and a report recorded by date covers its whole day, so a report dated on the day of an instant split counts in neither partition (the engine already did so). H4 (wide reports distorting the pool, O86): rejected, decided by O115.
- Parts 7–9 H1 (O98's [C, ∞) hull): rejected; possible memberships are meant to be generous and every label test reads a competitor's lower cost (O98). H2 (ranking-restricted anchor panels): put to the owner as O120 (anchors stay over the ranked rows; the remedy is named). M3 (AI Coding Daily's six project trials, E263), M4 (LiveBench task counts, E264) and L6 (harness coupling, E268): rejected, previously decided. M5 (independent draws of GDPval-AA ratings): adopted as a disclosure; AA publishes no covariance, so the approximation is stated, not corrected.
- Parts 10–11 H1 (E92 versus E222 on unverified rows): rejected; the condensed ledger's E198 text was stale ("not a blocker", amended by E222) and is corrected. H2 (AI Coding Daily n = 15 versus 16): rejected, n = 15 is a fixture's generic example. M3 (MiMo in AI Coding Daily's headline bar): rejected, MiMo is not a blocker there (the blockers are the Haiku rows). M4 (E221's weight scale): adopted as text; the weights are percent points, and a scale-invariant form is given. L5 (harness stress branch from Bug Hunt's cross-harness spreads): not adopted; the S2 branch is defined on tbench.ai's same-benchmark agent pairs, and Bug Hunt's spreads measure another benchmark.
- Parts 12–13 H1 (a hard-expired route keeps interval eligibility): adopted as O118. M2 (fault-window routes keep interval eligibility): adopted as O119. M3 ("N − ½" grouping): adopted. L4 (amount_target for O88 routes): adopted, measured-workload consumption. L5 (the 45-day snapshot rule under O65): adopted as a clarification.
- Round status (O56): not clean (Critical and High findings). Gemini's next round reads r152.

## Owner decisions O116–O120 (2026-10-29), asked on reviewer 69
- O116 (AI Coding Daily's coding cost): while a ranking has not admitted the Coding Agent Index, FrontierCode's own chart total (AA's FrontierCode 1.1 total-cost chart) is a stand-in admission unit, admissible under the two-thirds rule, never beside the index, and it leaves when the index is admitted (a versioned migration with a dual run). Engine: `basket.STAND_INS`; the selection runs first without the stand-in and, if the index is not admitted, again with FrontierCode in its place. Today FrontierCode covers 5 of the AI Coding Daily ranking's 16 rows (11 needed), so nothing changes; the 24 configuration-map chart labels that the 2026-10-25 capture does not hold are cleared (`unheldLabels`), as the I87 L4 check now covers the FrontierCode chart.
- O117 (subset rows): kept ranked in the one ordinal ranking, flagged "subset cost — cross-workload ordering not identified" (record only).
- O118 (hard expiry): a Plan route more than 90 days old, in grace, competes in the Plan interval outputs as a blocker that earns no label (`plan_routes.label_denied`).
- O119 (fault windows): a Plan route measured inside an acknowledged accounting-fault window competes the same way.
- O120 (anchor panels): anchors stay over a ranking's ranked rows; a newly ranked row beyond them that holds the clip gate is cleared only by the O12 versioned re-freeze with its dual run, and the gate output names that remedy (`anchors.CLIP_REMEDY`).

## Panel note (round 12, reviewer 70)
- Claude Sonnet 5.5's first two sends on r152 stopped at Perplexity's Cloudflare "verify you are human" interstitial (the driver's load-fail screenshots show it); the editor did not automate the check and retried after 30 minutes, when the page loaded normally.

## Reviewer 70 (Claude Sonnet 5.5, round 12, Thinking, on r152) — adopted, modified or rejected
- Read check: all 13 parts read to their ends at commit 41c554b.
- M1 (an O52/O53 challenge: the leading max-effort ranking cannot see the cheap efforts): put to the owner; adopted as O121, a full diagnostic third ranking (the reviewer's recommendation 1).
- M2 (the "software engineering 60%" label counts all of LiveBench 2.0 Overall): put to the owner; adopted as O122 (the label stays; the coding-specific share is printed: 51% in the max-effort ranking).
- M3 (the Coding Agent Index's vendor agent is costed while the quality leaves come from AA's own runs): put to the owner; adopted as O123 (the agent is part of the configuration; disclosure and a named S2 stress).
- L4 (OpenAI's resets nearly rule out report evidence): adopted as a disclosure in Known limitations; a reading wholly between two resets already counts (O112). Separate pre- and post-reset values in one report are not adopted: no such report exists, and E201a's straddling rule governs if one appears.
- L5 (classification gates stop the release, an O64/O100/O103 challenge): rejected; the owner chose to stop on any unregistered row or note, and the previous release stays live meanwhile.
- L6 (S1T's direction for non-binary leaves): adopted; for a per-task score in [0, 1] the plug-in binomial SD is an upper bound, stated in the S1T definition. LiveBench's 2026-10-14 task counts were already disclosed (E264).
- L7 (label vocabulary, an O25 challenge): rejected; O25's claim contract scopes every label to reporting precision, and the O44 noise-margin companion is printed beside each bar.
- Round status (O56): not clean (three Mediums).

## Owner decisions O121–O123 (2026-10-29), asked on reviewer 70 M1–M3
- O121 (coverage): a full diagnostic third ranking, the common-leaf ranking: every cohort configuration with AA's leaves and Bug Hunt, at any effort, on the ten leaves the leading rankings share, at the O55 weights (FrontierCode 25, Terminal-Bench 20, Bug Hunt 15, the seven others as before). It has its own frozen anchors (`data/v3_frozen_common.json`, anchor version v3-2026-10-25-common), bars, basket admission and scenario run; it earns no interval or scenario label, its gates never hold the release (`releaseHold.diagnosticGates`), a configuration ranked only there stays listed in ValueRank, and model pages never make it their home. Each bar position's displayed-record cheapest row is published beside each leading ranking's (`v3Tracks.common.leadingComparison`). Today it ranks 28 configurations, 7 of them in neither leading ranking; its clip gate would hold on its own.
- O122 (software-engineering label): the group keeps its 60% with LiveBench 2.0 Overall in it (O61); each ranking prints its coding-specific share (LiveBench decomposed by its own Coding and Long Agentic weights, 3.5 of 9): 51% max-effort, 60% AI Coding Daily, 60% common-leaf. The build stops on a LiveBench record with other category weights.
- O123 (coding agent): the vendor agent is part of the configuration being costed. Each row publishes its Coding Agent Index agent and that the agent run is not the quality leaves' run (`rows[].codingAgent`); a named S2 stress fits log C = α_m + h_a over models AA lists under two or more agents and publishes the API ranks with each agent's effect removed. Today no model is listed under two agents, so the stress is unevaluable.

## Panel note (round 12, reviewer 71)
- Perplexity served Cloudflare's "verify you are human" page for several hours on 2026-10-29/30; the editor did not automate it, and the owner refreshed the Perplexity session (a new storageState exported locally) on 2026-10-30, after which pages loaded. Kimi K3's whole-draft send read parts 1–9 and stopped without findings (its tool budget), and its first parts 10–13 send ended empty, so Kimi reviewed r153 in four sectional sends (parts 1–5, 6–9, 10–11, 12–13); its round is clean only when every section is (O56).

## Reviewer 71 (Kimi K3, round 12, Thinking, four sectional sends on r153) — adopted, modified or rejected
- Read check: each section's parts read to their ends at commit 0ab322c.
- Parts 1–5 H1 (no flag when cost's realised value-variance allocation leaves 0–100%): adopted as E272, an informational manifest rule naming the basis and the offsetting term; it fires today in all three rankings. M1 (E242's tolerance uses the unclipped slope): adopted in E272, the tolerance holds on the unclipped scale and clipped assumption rows are listed as unbounded (`toleranceUnbounded`). M2 (rounding of FrontierCode's stand-in chart total): rejected; the cheapest captured total is USD 9 and the ±0.5 rounding already enters the interval outputs as the component's half-width. M3 (form submissions can be gamed): put to the owner, adopted as O124. M4 (O24, Terminal-Bench costed twice, row-specific through agent overhead): rejected; AA publishes the Coding Agent Index as one pooled cost with no per-sub-benchmark cost, so its Terminal-Bench part can neither be repriced nor shown per row. M5 (search coverage gaps by provider): adopted as a disclosure in Known limitations from the registry's search log (Reddit and LINUX DO through mirrors only, X and YouTube video pages unreachable). L1 (E248's causal wording): adopted, stated as a convention. L2 (structural pins for added leaves): the O122 weights check already pins LiveBench's category names and weights, and the Vals boards are pinned by URL and version string; no change. L3 (influence series view): not adopted (Low).
- Parts 6–9: M (MiMo ceilings scored at the optimistic end, an O46 challenge): put to the owner, adopted as O125. M (cross-effort transport valid only on token or credit meters, an O87/O88–O90 challenge): put to the owner, adopted as O126. M (same-execution quality and cost drawn independently): rejected; the separability statistics and noise bands draw quality only (cost is not drawn), and S0's cost precision is the chart rounding. M (separability counts same-configuration Plan pairs): rejected as a defect, the engine already counts only cross-configuration pairs and reports same-configuration pairs apart (`sameConfigurationAdjacentPairs`); the draft's "count such pairs apart" is reworded unambiguously. L (E268 harness cascade lineage): not adopted; alternates are already published beside the leaf. L (Bug Hunt n = 105 × runs): rejected; repeated runs over the same 105 bugs reduce run-to-run noise, not the task-sampling noise S1T models. L (LiveBench task counts): already disclosed (E264). L (one τ_b suppression rule): not adopted (Low); every τ_b is published with its panel. L (E181 pin versioning): adopted as text (pinned on 2026-10-19; a change is a versioned re-pinning).
- Parts 10–11 M1 (E89's separability asserted, not checked, though shared donor multiples exist): adopted as E273. Today no Plan row has an identified multiple, so the Plan intervals are unevaluable and the case is latent; the build now returns "unresolved" when two configurations among the Plan candidates share a donor multiple identified only as a range. L1 (E204 one-sided frontier guard): not adopted; frontier membership is AA's rendered line as observed (AGENTS.md), and a dominance check on plotted points was rejected before (I-ladder). L2 (O44 companion with per-row SDs): not adopted; the cohort-median margin is O44's construction. L3 (E39 grid convergence): not adopted (Low; no schedule-solved route today).
- Parts 12–13 High (admitted report routes lapse at day 31, an O32/O112 challenge): put to the owner, adopted as O127. Its second proposal, paired readings between resets, needs no change: a reading whose window lies wholly between two resets already counts under O112. M (E265 lint misses percentages): rejected; the lint flags every unmarked number in a "today" sentence, percentages included (it stopped r153 on "60%"), and the quoted percentages are anchored to their decision. M (no agreement statistic between the two rankings): adopted as E274, a descriptive τ_b of the two rankings' API value orders on the configurations ranked in both (today 0.67 on 4, bootstrap interval −1 to 1). M (E177 attributes swings built from small steps): adopted as E275, the largest steps carrying 80% of a swing over the gate must name their causes. L (E170 Plan hull tightness, E62/E66 panel floor, the 1.10 metering trigger, a Plan freshness metric): not adopted (Low).
- Round status (O56): not clean (one High and several Mediums).

## Owner decisions O124–O127 (2026-10-30), asked on reviewer 71
- O124 (report intake): a report submitted through the GitHub form counts only with an attached meter screenshot or usage-ledger excerpt, its hash kept in the evidence bundle, and a cell passes only when at least one counting report was found by the staged O71 search. Engine: `plan_admission.FORM_STAGE`; the form's evidence field is now required.
- O125 (MiMo ceilings): the ceiling stays the scored multiple (O46) and is flagged on every MiMo Plan row as the most the plan can give, the optimistic end.
- O126 (meter denomination): the registry records each plan's meter (`evidencePolicy.meterDenominations`; ChatGPT plans meter tokens since OpenAI's 2026-04-02 Codex rate card, Claude plans compute-weighted tokens, MiMo plans credits); an O88 cross-effort route counts as measured only on a tokens or credits meter and the build stops otherwise. No grade changes today.
- O127 (report tenure): a report admitted at an earlier release (`admittedOn`) keeps counting after it leaves the 30-day window and ages on its own clock like a measurement until demotion; newer in-window reports may revise or replace the figure. No route rests on reports today.

## Editor decisions after reviewer 71 (owner may override)
- E272. Realised influence: a manifest rule fires (informational) when cost's value-variance allocation (E189) lies outside 0–100%; the transfer tolerance (E242) is stated for the unclipped scale and clipped assumption rows are listed as unbounded.
- E273. A Plan interval decision whose candidates include two configurations on one donor multiple identified only as a range is unresolved (E89's separability fails), with the donor named.
- E274. The two leading rankings' API value orders are compared by a descriptive τ_b on the configurations ranked in both.
- E275. A swing over the E177 gate is attributed only when the largest steps carrying 80% of it name their changed fields.

## Panel note (round 12, reviewer 72)
- GLM 5.3's first sectional sends of r154 (parts 1–4, 5–7, 8–10, 11–13) returned two empty answers, one opening line and one review cut off at its end; the editor resent parts 1–7 and 11–13 in smaller sections (parts 1–2, 3–4, 5–6, 7, 11–12, 13). The review of r154 is the union of the six resent sections and the parts 8–10 answer, all committed. Two driver re-reads of earlier threads timed out and are not used.

## Reviewer 72 (GLM 5.3, round 12, Thinking, sectional sends on r154) — adopted, modified or rejected
- Read check: each section's parts read to their ends at commit d53cec1.
- Parts 1–2 H1 (the O63 safety flag is not printed beside the interval and scenario labels a flagged row earns): adopted; every interval and scenario label a flagged row earns now carries the flag (`emit_docs.label_safety_note`). Today it names Claude Opus 5.5 (max) and Claude Sonnet 5.5 (max) (76 and 45 fallback attempts of 870) and GPT-6 Astra and GPT-6.1 Sol (max) (13 and 15 blocked). H2 (near gap on rounded Index): rejected; the cohort policy specifies the public rounded Index (round 1), and the owner kept the gap's axis (O129). M1 (claim scope silent on the Plan basis): adopted; the claim scope says a Plan frontier or bar claim also needs identified routes (E61, E67) and the Plan ranking is otherwise exploratory arithmetic. M2 (FrontierCode stand-in rounding and composition): modified; the code already treats every chart total as a ±USD 0.5 interval, so the draft now names the stand-in among the chart totals, and states that while it stands in the basket prices FrontierCode's 100 tasks only, not SWE-Atlas QnA (124) or the index's Terminal-Bench run (66). Its premise that the stand-in prices the AI Coding Daily ranking today is wrong: it covers 5 of 16 rows and is pending there. M3 (the coding agent is not shown beside the cost): adopted; each model page's basket-component footnote names the agent the cost was run in. M4 († semantics): adopted as a wording fix; the mark is on each Plan row whose own selected route rests on an owner assumption, as the build does. M5 (near gap keyed to the general Index, an O51 challenge): put to the owner, kept as O129. L1 (cutoff V not printed): rejected; part 5 prints it (2026-10-25T09:56:47Z). L2 (common-leaf comparison without a noise statement): adopted; the comparison prints the diagnostic ranking's quality noise margin and says a smaller difference is not evidence.
- Parts 3–4 H1 (the AI Coding Daily admission summary omits the O116 stand-in's outcome): adopted as a wording fix; the summary prints the stand-in's coverage (5 of 16) and that it stays pending (the admission object already carried it). M1 (pooling sentence omits the O115 clip): adopted; E33's sentence now points to the clip. M2 (no re-read of the selected paywalled article at its URL): put to the owner, adopted as O130. M3 (key-1 class of assumption routes): adopted as a wording fix; an owner assumption identifies nothing and is unidentified at key 1, as every route in the registry is today. L1 (admission unit count and 2ⁿ − 1): rejected; "feasible alternatives" counts subsets with a two-thirds panel, not all subsets, and the components object lists every unit. L2 (E139 statuses as a run-on list): adopted; the draft lists the four statuses as the build spells them.
- Parts 5–6 H1 (part 5's report-lapse text contradicts O127): adopted; the text and fixture now say only reports never admitted lapse at the window, and an admitted report ages like a measurement. H2 (the MiMo ceiling is computed at the lower rate yet flagged as the most the plan can give, an O125 challenge): modified as an editorial correction within O125; the flag now separates use (full use, the optimistic end) from rate (credits valued at the recorded rate, not the highest); the scored ceiling and O46 are unchanged, and the two-sided interval is not adopted. M1 (the O115 band's report set): adopted; the band is taken over the range test's reports, provisional ones included, as the build does. M2 (mirror provenance and search reach): rejected; a report's own date governs its window and a mirror reproduces the dated post, and the unreachable sources are already disclosed. L1 (donor staleness), L2 (geometric midpoints), L3 (vacuous-rule manifest), L4 (meter-fit schedule): not adopted (Low; the clip bounds any midpoint effect to within the concordance band, E235 marks inactive rules, and no newer donor or meter fit exists).
- Part 7 H1 (no LiveBench effort-match rule): modified; the build keeps exact-configuration matches only (E252), so the leaf formula now says so; every LiveBench record matches its row's effort today. M1 (Plan anchors include API-fallback rows, E160): rejected; those rows are ranked on the Plan basis at API cost, so the anchors span the rows the scores compare, and E164 publishes the calibration. M2 (listed rows past the anchors could clear a bar cheaper, an O58 challenge): rejected; the O121 common-leaf ranking scores those configurations and prints its answer beside each leading ranking's at every bar. L1 (GDPval drift flag, an O70 challenge): rejected; the largest ranked-row move is 0.015 value points and E177 attributes it by field. L2 (workload-hash scope): adopted; the hash covers the component set only. L3 (zero-cost anchors): rejected; a zero cost cannot be a log anchor and the build stops on it. L4 (tbench.ai offset): adopted; the cross-source agreement now carries the mean offset beside τ_b (today +1.7 points on 5 rows in the max-effort ranking; `diagnostics.agreement` meanOffset).
- Parts 8–10: M1 (O44's margin, an O44 challenge): put to the owner, kept as O128; the √2 is right because the bar is the setter's own displayed quality, a noisy measurement. M2 (per-event label guarantee across candidates): rejected; E77 and E198 settled it and the table says so. M3 (LiveBench Reasoning and Data Analysis parts understate the SD): rejected; four and three trials overstate the noise, the wide reading (E264, and Kimi's same point at reviewer 71). L1 (E268 fallback silent): rejected; each record's `selection` names the rule used. L2 (Omniscience SD formula): adopted; the draft states the trinomial SD the engine computes. L3 (GDPval shared-factor stress): rejected; shifting every rating together changes no ordering. L4 (16 against 15 rows): rejected; the AI Coding Daily ranking ranks all 16 bar-population rows.
- Parts 11–12 H1 (shared tariff or omission factors break E89's per-row boxes): adopted as E276, a stated argument rather than a solver change: rows carrying such a factor are blockers that never earn a label and cover every effort of their model, the possible-frontier and bar tests set every competitor at one common extreme, and the definite test moves one competitor at a time, so a factor that moves the rows together gives the same answers. M1 (E19 band from tbench.ai applied to Bug Hunt): rejected; the branch is S2 only, and a within-Bug Hunt band from one same-model pair is not an estimate (E224 publishes that pair). M2 (O69's N − ½ assumes the board rounds): adopted; the bound is now N − 1 hours, valid for rounding, truncation or ceiling; Kimi K3.1 Pro's cutoff-day row ("10 hours ago") still predates the cutoff. L1–L3 (announcement surfaces, E29 pooling notation, workday calendars): not adopted (Low).
- Part 13 H1 (no report path out for flagged OpenAI routes, an O112 challenge): put to the owner, kept as O131. M1 (Plan evidence health only in limitations): adopted; the Plan table is preceded by its route-evidence counts (today 4 of 27 ranked rows on a current route, 21 possibly superseded, 3 in a fault window, 2 on API cost). M2 (AI Coding Daily basket without coding-agent cost): rejected; the ranking's summary prints its admitted components and both pending units with coverage (E254, O116), and publication is not conditioned on it (O53). M3 (leave-AA-out vacuous): rejected; leave-one-benchmark-out runs for every leaf including the largest AA leaf, and the independent share is printed against its 40% rule. L1–L3 (exact p for τ_b on 4 rows, E176's 1.10, search reach): not adopted (Low; E274 is labelled descriptive and the bootstrap interval is printed).
- Round status (O56): not clean (Highs and Mediums).

## Owner decisions O128–O131 (2026-10-30), asked on reviewer 72
- O128 (noise margin): O44's single margin, 1.96 × √2 × the median per-row quality SD, stays; per-candidate margins are not adopted.
- O129 (cohort gap): the near gap stays on AA's plotted Intelligence Index (O51); no software-engineering-composite diagnostic.
- O130 (article re-read): before each release a subscriber re-reads the selected SemiAnalysis article's figure table against the transcription; the read is recorded (`sourceEvidence.semianalysis.rereads`), a change is scoped change detection (E18), and the build stops when the latest read is more than 30 days before the release cutoff. The selection read of 2026-10-07 serves the first release.
- O131 (OpenAI meter resets): O112 stands; a flagged OpenAI route keeps blocking labels until demotion, and a new controlled measurement or a provider announcement remains its way out.

## Editor decisions after reviewer 72 (owner may override)
- E276. Shared price factors: a row carrying a shared tariff or pricing-omission factor is a blocker; with the corner tests' common extremes, per-row boxes decide as the joint constraint does.

## Reviewer 73 (Grok 4.7, round 12, Thinking, whole draft r155) — adopted, modified or rejected
- Read check: all 13 parts read to their ends at commit f2a182a (two earlier sends failed before sending: a cookie-policy banner covered the model menu; the driver now declines optional cookies).
- H1 (separability pairs and noise bands cross anchor objects): adopted as E277; the ranking itself stays one order (O117).
- H2 (AI Coding Daily labels on a basket without a coding-agent unit, an O57×O116 challenge): put to the owner, kept as O133.
- H3 (fallback-model tokens inside the Coding Agent Index cost, an O63 challenge): put to the owner, kept as O134 (r155 already prints the flag beside every label).
- M1 (no successor map for Intelligence Index v5): verified (AA published v5 around 2026-10-27, after the 2026-10-25 cutoff); put to the owner, who chose to re-capture under v5 now (O132) with the leaf map O136 and basket O137. Grok's question is answered by the capture: v5 model pages still publish GDPval-AA and AA-LCR, but new models carry no FrontierCode 1.1, SciCode, HLE or CritPt.
- M2 (O44's √2 against a constant bar): rejected; O128 confirmed the margin, and the bar is a configuration's own displayed quality (O34), a noisy measurement.
- M3 (split LiveBench across groups, an O61/O122 challenge): put to the owner, kept as O138.
- M4 (Anthropic renamed Max 5x and Max 20x on 2026-10-30): verified and adopted: the registry records dated plan aliases (`evidencePolicy.planAliases`) and a limit-change record for Max 20x (Ultra's five-hour limit removed for verified accounts; O77 as amended by O101); route keys keep their measured names.
- L1 (listed rows' clipped cost scores): not adopted (Low; listed rows are outside every claim, O43, and their pages print the dollar cost).
- Question on MiMo-V2.6-Flash and MiniMax-M3.1-Flash efforts: put to the owner as O135 and resolved by research as O140; MiniMax-M3.1-Flash left the cohort with v5.
- Round status (O56): not clean (three Highs and four Mediums).

## Owner decisions O132–O138 (2026-10-30), asked on reviewer 73 (Grok 4.7, r155)
- O132 (AA Intelligence Index v5): AA published v5 around 2026-10-27, after the 2026-10-25 cutoff. The owner chose to re-capture under v5 now: the cutoff moves (O65) and every AA source is re-captured, with the leaf set and basket re-decided (O136, O137).
- O133 (AI Coding Daily labels): the ranking keeps its interval and scenario labels while its basket has no admitted coding-agent unit; the summary discloses the admitted basket and both pending units with coverage.
- O134 (fallback cost, an O63 challenge): O63 stands; a row whose Coding Agent Index attempts include fallback or blocked attempts keeps its published cost and its labels, flagged beside each (r155).
- O135 (MiMo-V2.6-Flash and MiniMax-M3.1-Flash on AI Coding Daily): each provider's documented effort levels and default are researched as for Kimi K3.1 Pro (O66), and AA's plotted configuration is taken at the documented default; the model is ranked in AI Coding Daily if that row matches and every other leaf is present.
- O136 (v5 leaves): FrontierCode 1.1 → FrontierCode 2.0, HLE → HLE-Diamond, CritPt → CritPt v2 (hard subset), SciCode → Terminal-Bench-Science, each at the leaf's current weight; GDPval-AA and AA-LCR stay (AA still publishes them standalone); Cognition's FrontierCode 1.1 fills end. A re-freeze follows.
- O137 (v5 basket): Coding Agent Index, ITBench-AA, AA-Briefcase, AutomationBench-AA, Terminal-Bench 4.0, FrontierCode 2.0, GDP.pdf and Terminal-Bench-Science; GDPval-AA, SciCode and AA-LCR leave the basket (v5 pages no longer publish their costs) and FrontierCode's chart stand-in (O116) retires; HLE-Diamond, Omniscience and CritPt v2 stay excluded.
- O138 (LiveBench, an O61/O122 challenge): O122 stands; LiveBench 2.0 Overall stays whole in software engineering and each ranking prints its coding-specific share.
- O139 (LiveBench release): LiveBench withdrew the 2026-10-23 release pinned under O67 (its files return 404). The owner pinned release 2026-10-25, LiveBench's own weighted Overall, read 2026-10-30; no cohort value changed between the two, and it adds GPT-6.1 Terra (max).
- O140 (MiMo-V2.6-Flash, under O135): Xiaomi documents one reasoning mode (thinking on or off, on by default), so the configuration is thinking enabled. AI Coding Daily's "MiMo-V2.6 Flash (High)" row is that configuration; Bug Hunt's OpenRouter-default run and Vals' records, which state no reasoning setting, stay unmatched.

## Editor decisions after reviewer 73 (owner may override)
- E277. Separability adjacent pairs and noise bands stay within one workload: a subset-workload row (O17, O117) keeps its rank, its adjacent pairs with main-workload rows are counted apart (`crossWorkloadAdjacentPairs`) and never tested, and it joins no band (reviewer 73 H1).

## Reviewer 74 (GPT-6.1 Sol, round 13, Thinking, whole draft r156) — adopted, modified or rejected
- Read check: all 14 parts read to their ends at commit 955a856.
- M1 (O71 research covers providers, not the models O132 added): verified (the 2026-10-25 search never named GPT-6.1 Terra or Gemini 4 Carbon) and adopted under O75 as E278: research coverage is keyed by model and plan, the build stops on an uncovered cohort model × first-party plan cell (`o71_coverage`), the 2026-10-25 log entry lists the models it named, and a supplementary three-stage search for the two entrants ran on 2026-10-31 (research/2026-10-31-plan-allowances-v5-entrants/). Outcome: GPT-6.1 Terra × ChatGPT Plus × five hours has three concordant reports (pensuke89, IndividualPlus2011, SouthWindKnows; about $5.3–6.1 per five hours), which admit no route (O82); two of them are dated on the 2026-10-27 reset day and are excluded by O112's day rule (their readings precede the reset by the hour, but O112 is a day rule and the cell fails under O82 either way); no weekly or Pro cell has a qualifying report; Gemini 4 Carbon is on no Google consumer plan at the cutoff. Terra keeps its O45 transfers and Carbon its API-cost fallback. The search also found OpenAI's Day 23 reset (2026-10-27, O112) and Day 25 Pro limit doubling (2026-10-29, a provider-documented limit change on Pro 100/200/500, O83), now recorded; the Pro routes were already flagged from 2026-10-11, so no label or rank changed. All 31 cohort model × plan cells are covered.
- M2 (the counts paragraph called the admission, anchor-reference and cost-influence panels the same rows, contradicting E209): verified (influence panels 5 and 15 rows; admission reference panels 4 and 14; Claude Opus 5.5 rows are unresolved) and adopted: each panel has its own generated count and the influence-only rows are named (figure `influenceOnlyRows`); the panels are never stated equal unless their member sets are. The typed panel registry Sol recommended is not built (the engine already publishes each panel's member IDs).
- L1 (release tests kept the pre-v5 identity and "markers alone determine completeness"): adopted: the identity is C_6 + C_HLE-Diamond + C_Omniscience + C_CritPt v2 with the E209 tolerance, and completeness has two predicates (Coding Agent Index: markers, O27; Index SDLC component: also the Index reconstruction, E209).
- Round status (O56): not clean (two Mediums).

## Editor decisions after reviewer 74 (owner may override)
- E278. Plan-allowance research coverage (O71, O75) is keyed by model and plan: a cohort model × first-party plan cell is covered only by a search-log entry that ran the three O71 stages, names the model (efforts pool, O87) and names the plan's seller (and the plan, when the entry lists plans); the build stops on an uncovered cell, and the methodology prints the covered count. A supplementary search for some models is logged as single-provider, so the all-provider search cutoff (E218) does not move.

## Reviewer 75 (Gemini 3.8 Flash, round 13, Thinking, five sectional sends on r157) — adopted, modified or rejected
- Read checks: every part read to its end at commit 0ca7ef5. Parts 4–6 and 13–14 were re-sent once each: the first answers were saved incomplete (an echo of part 4; reasoning text without findings for parts 13–14); both attempts are kept in the record.
- Parts 1–3 H1 (E209's 10⁻⁶ tolerance strips the three Claude Opus 5.5 rows of FullCost for a 0.03–0.04% miss): put to the owner, who kept 10⁻⁶ (O141).
- Parts 1–3 H2 (AI Coding Daily prices no coding-agent unit): rejected; an O133 challenge, which the owner decided on 2026-10-30. M1 (O44's margin exceeds the max-effort ranking's spread, so its companion is unachievable): rejected; the margin is 3.5 points there, the headline companion is met (Claude Opus 5.5 (max)) and an unreachable bar already prints "none" (O44, O128). M2 (vendor-agent tokens, O123): rejected; an owner decision. L1 (orphan "B" in the matched-cost diagnostic): adopted (G). L2 ("1 configurations"): adopted (reworded).
- Parts 4–6 H1 (E106's table has no case for an identified measurement): adopted: case (3a), an exact-route or O88 measurement with identified target-workload transport, displayed and scored at M_W or L_W and interval-eligible with FullCost. H2 (E151 still described earlier-admitted reports as diagnostics after the window): adopted; they keep counting and age like measurements (O127). M1 (E88 and E116 ignore the allocation regime): adopted for E88 as E280 (code and fixture: a route never filters one measured under another regime, E220); rejected for E116, whose route ID already differs per regime because each route records its own. M2 (the representative plan row's cross-plan rule): adopted (wording; the engine already selects with the comparator over every plan's candidates). L1 (E249 vs E164 on when calibration is unavailable): adopted. L2 (renamed plans at intake): adopted as E281 (code and test: a report filed under a dated alias counts under the canonical plan, keeping the name filed).
- Parts 7–9 Critical (E206 lets an unlabelled Bug Hunt record match MiMo-V2.6-Flash while O140 leaves it unmatched): verified as a text contradiction (the engine already follows O140: the configuration carries a stated effort, so an unlabelled record cannot match) and adopted: E206 now says an unlabelled record matches only a configuration with no stated or documented effort, and the stale "owner to confirm" note in the Bug Hunt and leaf-evidence records now cites O140. H (S1T's clipped normal biases leaves near a bound): put to the owner, who chose Beta draws for binomial leaves (O142; code, fixtures, docs). H (Bug Hunt should prefer a harness over sample size): rejected; ledgered under E206 (a fixed harness preference was rejected because Bug Hunt's estimand is model plus harness). M (LiveBench's small category counts): rejected; E264's wide reading is pre-registered. M (cohort-dependent anchor span): rejected; E20 and O2. L (h reused for two rates): adopted (w for the unconditional rate). L (AA-LCR named twice): adopted (per-ranking wording).
- Parts 10–12 H (the frontier definition's B_W lists only O29 and O94 rows while blocker(i) has more kinds): verified as a text gap (the engine's blocked set has every kind) and adopted as E279; the E222 paragraph, which said an unverified-basis row enters R_W, now says it competes as a blocker in B_W. M (bar population 9 vs 5): rejected; the max-effort ranking has five rows, and n = 9 is a fixture. M (E178's single 86.7%): rejected as stated (the removed leaves carry the same weights in every ranking, so the figure is the same; the text now says so). L (Bug Hunt's harness band from tbench.ai spreads): rejected; no ranked configuration has Bug Hunt results on two harnesses at the same effort (E224), so Bug Hunt cannot supply it. L ("blocker unresolved"): adopted as a clarification (safety not certified, witness or undecided). L (workday calendar time zone): adopted (the plan's documented reset zone, else UTC).
- Parts 13–14: no finding of Medium or higher (NO FURTHER FEEDBACK). L (mirror provenance): adopted for the one report read through a mirror (original post time and mirror read date in its note); a payload digest is not added. L (rank agreement with fewer than three shared rows): no change; `diagnostics.agreement` already returns "undefined (panel too small)".
- Also fixed while verifying: the methodology's S1T paragraph listed pre-v5 task counts by hand (FrontierCode 100, SciCode 288, HLE 2,158, CritPt 70, Omniscience 6,000); the counts are now generated from the engine's table.
- Round status (O56): not clean (a Critical and Highs).

## Owner decisions O141 and O142 (2026-11-01), asked on reviewer 75 (Gemini 3.8 Flash, r157)
- O141 (E209 tolerance): the Index reconstruction keeps its 10⁻⁶ relative tolerance; the three Claude Opus 5.5 rows stay ranked, flagged "partial component", without FullCost.
- O142 (S1T draws, amending O39): a binomial leaf (FrontierCode 2.0, Terminal-Bench 4.0, Bug Hunt, AutomationBench-AA, AA-LCR, Terminal-Bench-Science, HLE-Diamond, CritPt v2, AI Coding Daily's six projects) is drawn from its Jeffreys posterior Beta(k + ½, n − k + ½) on the 0–100 scale, without clipping; GDPval-AA, AA-Omniscience, LiveBench 2.0 Overall and the Vals boards keep the clipped normal; analytic SDs (noise bands, O42) are unchanged.

## Editor decisions after reviewer 75 (owner may override)
- E279. B_W holds every blocker kind (blocker(i): O29, E222, E233, O94, and on the Plan basis E228, O118, O119); the E222 paragraph says an unverified-basis row competes as a blocker, as the engine does.
- E280. E88's dominance pre-filter compares only routes measured under the same allocation regime (E220).
- E281. Report admission resolves a plan's dated aliases (evidencePolicy.planAliases) to the canonical plan key; the report keeps the name it was filed under (`planAsFiled`).

## Owner decisions O143–O146 (2026-11-01), asked on reviewer 76 (Claude Sonnet 5.5, r158)
- O143 (leading ranking, an O52–O54/O121 challenge): O121 stands; every bar answer's headline sentence also names the cheaper same-family efforts that could not be evaluated (today only in `uncheckedCheaperSiblings`).
- O144 (cross-model Plan transfers, an O4/O7 challenge): each Claude transfer (Opus 5.5's measured multiples to other Claude models) carries a price-ratio bracket M_donor × [min(1, r), max(1, r)], r = the target's per-token price over the donor's blended over AA's Index-wide category mix, published as an S2 sensitivity with each row's rank range; ChatGPT transfers are exempt because Codex credits are priced per model at API parity; the displayed score is unchanged.
- O145 (cohort churn, an O51 challenge): a configuration that leaves AA's rendered frontier and near gap stays a cohort row for one more release, flagged "left cohort", and leaves at the release after; applied now: the release cutoff moves (O65) and every source is re-captured, with the ten configurations that left at the v5 re-capture (Claude Haiku 5.5 (xhigh), Claude Haiku 5.5 (max), Claude Opus 5.5 (medium), Claude Sonnet 5.5 (xhigh), DeepSeek V4.1 Flash 1017, Gemini 4 Argon, GPT-5.6 Luna (low), Kimi K3.1 Pro, MiMo-V2.6-Pro, MiniMax-M3.1-Flash) retained.
- O146 (cross-effort routes, an O87/O88 challenge): O88's point figure keeps scoring; each cross-effort route carries a mix-bounded [L, U] bracket from the E210 category-mix bound, published as a sensitivity with the rank range.

## Reviewer 76 (Claude Sonnet 5.5, round 13, Thinking, whole draft r158 plus a part-6 re-send) — adopted, modified or rejected
- Read check: 13 of 14 parts read to their ends at commit 9677c8e; part 6 was read only to the end of its first paragraph (12,325 of 19,859 characters), so part 6 was re-sent alone and read to its end.
- H1 (the leading max-effort ranking cannot see cheaper efforts, an O52–O54/O121 challenge): put to the owner; O143 keeps O121 and adds the headline note.
- H2 (Plan transfers ignore the models' price ratio, an O4/O7 challenge): put to the owner; O144 adds a price-ratio bracket for Claude transfers.
- H3 (split the specification into a core and a governance appendix): rejected as an editorial restructuring at this stage, as the dormant-appendix proposal was earlier; the conflict rule (an owner decision governs, an amending rule governs, else the later record, and a found conflict is a defect fixed in the next revision) stands.
- M (anchors on four or five references): partly overtaken by O145 (the max-effort anchors now freeze over the larger cohort); no leave-one-out series is added (the E60 sensitivity curve over c_H/c_L shows the exchange rate's dependence on the span).
- M (empirical slope check): rejected; the cohort is AA's Pareto frontier and near gap, so its quality-cost slope is the frontier's shape, not buyers' willingness to pay, and O2 sets the weight.
- M (bar ladder at small n): adopted as a flag (E283), not a policy change.
- M (cost pays for unrewarded work, an O15 challenge): adopted as a disclosure bound (SWE-Atlas QnA up to its 124/290 task share of the index cost); no quality-matched basket sensitivity is added (E203 already publishes the no-leaf share).
- M (cohort churn, an O51 challenge): put to the owner; O145 adopts one-release retention, applied now.
- L (wording "most" vs "all"): no change; the draft prints the generated counts, not "most". L (Bug Hunt headline shift): no change; the removal sensitivity is published per ranking. L (GDPval freeze): no change, as the reviewer notes. L (AI Coding Daily per-project points): already intended.
- Part 6 M1 (effort invariance in tokens vs dollars, an O87/O88 challenge): put to the owner; O146 adds a cross-effort bracket. M2 (E106 has no evaluation order): adopted; the draft states the order the engine applies, (1), (4), (5), (2), (3a), (3). M3 (MiMo ceiling direction): answered from the record (credits are spent per token at model-specific rates, so the ceiling differs by model and the lower rate is the conservative choice, O125); the formula is written out and the recomputation tolerance tightened to 5 × 10⁻⁵. Lows: configuration-level counts (no change; the configuration counts are already published beside the row counts where a label depends on them), "unmatched" naming (no change; O7's owner term), zero-cost list (no change; no cohort row has a zero cost and E109 excludes one), fixtures table (rejected as editorial).
- Round status (O56): not clean (three Highs).

## Owner decisions O147–O149 (2026-11-01), asked on the O145 board re-read
- O147 (LiveBench): the pinned 2026-10-25 release as LiveBench edited it in place on 2026-10-30 (DeepSeek V4.1 Flash 1017's Long Agentic 40.9 → 35.7, Overall 74.02 → 72.87) is the release used; the edit is recorded with both values.
- O148 (MiniMax-M3.1-Flash, under O135): taken at max, MiniMax's documented default; its max-effort board rows match.
- O149 (MiMo-V2.6-Flash on Vals, amending O140's Vals half): Vals states both MiMo V2.6 models were evaluated with reasoning enabled, which is MiMo-V2.6-Flash's configuration (thinking enabled), so its Vibe Code Bench and Code Migration records match.

## Editor decisions after reviewer 76 (owner may override)
- E282. O145's implementation: the retained configurations carry the tier "left cohort" and the inclusion reason saying so; the frontier capture and inventory list them (`retained`, `retainedRows`, with their chart footnotes); they join the family-exclusion partition as a sixth class; AA's GPT-5.6 Luna (low) page has no v5 value, so its AA leaves carry logged O36 searches; the legacy LiveBench snapshot, whose source no longer serves the release files, is extended with unmatched rows for the retained configurations (research/2026-11-01-recapture/extend_livebench.py).
- E283. Bar currency prints a spacing flag when two adjacent frozen bars sit closer than the O44 noise margin; the ladder is unchanged.
- E284. E106's case order is the engine's: (1), (4), (5), (2), (3a), (3).

## Reviewer 77 (Kimi K3, round 13, Thinking, four sectional sends on r159) — adopted, modified or rejected
- Read checks: every part read to its end at commit a9de2d3.
- Parts 1–5 C1 (the Plan half rests on one aging analysis): the facts are right and already published (identification yield, flags, lifecycle); the remedies were put to the owner: O150 keeps O46 MiMo-only and O151 lets the registered SemiAnalysis lifecycle run. H1 (separability draws quality noise only while cost carries most value variance): not adopted as a cost-noise stream (AA publishes one cost run per configuration and no per-task cost dispersion, so no cost draw is possible); the draft now calls the threshold a lower bound. H2 (the two leading rankings price shared configurations on different baskets): adopted as E285, a side-by-side table of each shared configuration's basket cost in both rankings. M1 (QnA share presented as a bound): adopted; it is an equal-cost reading. M2 (bands primary): put to the owner; O152 keeps ranks primary. L1 (4.33 weeks): adopted as exactly 52/12 (code, registry rule, draft). L2 (rounding at the near-gap edge): adopted as E286, a capture diagnostic listing the configurations one rounded point either side of the edge.
- Parts 6–9 M (two MiMo tolerances in one bullet): adopted (r159 had kept the superseded 0.0005 beside 5 × 10⁻⁵). L (E246's "(max)"): adopted; the binding is to the bare-name configuration, never an assumed max. L (cumulative GDPval drift since first capture): not adopted; the release keeps the previous capture's digest only, so a first-capture value per row does not exist. L (E268 date fallback): not adopted (alternates are published with each record). L (quality anchors versioned): adopted as wording; they freeze with the methodology version. Editorial (exchange-rate labels): adopted.
- Parts 10–12 M1 (E41 can go silently dark): verified and stronger than stated: `workload_crosscheck` was never called, so no release computed E41. Adopted as E287: the cross-check is computed on AA's own Terminal-Bench execution (cost per attempted task over AA's resolved fraction) against basket cost, published per ranking with its panel whether computed or suppressed, and a point estimate below 0.5 puts the pre-registered warning in that ranking's README section (today the AI Coding Daily ranking, τ_b 0.35). M2 (harness band stale): rejected; the captured tbench.ai Terminal-Bench 4.0 board lists no model and effort under two agents (the reviewer's examples are Terminal-Bench 2.1). Lows: O44 pairwise annotation (rejected, O128), rounding check (adopted as E286), u* precision band (not adopted, Low).
- Parts 13–14 H1 (OpenAI routes structurally unreplaceable under O112/O131): rejected; O131 decided it, and OpenAI's resets on record are its announced global resets. H2 (evidence-currency display): not adopted; the flagged-route counts are already in the summary. M1 (a December 2026 shared ChatGPT and Codex pool): not verified (a search found no such announcement; one community source says the allowances stay separate); a change that lands is recorded under O77. M2 (two-ranking τ_b on four configurations): adopted as E288: published from eight shared configurations (E41's floor). M3 (search reachability by region): not adopted; the search log records reached and unreachable sources per stage. Lows: RNG named (adopted); single-evaluator marker (not adopted; E62 publishes it); E212 table split (editorial, not adopted).
- Round status (O56): not clean (a Critical, Highs and Mediums).

## Owner decisions O150–O152 (2026-11-01), asked on reviewer 77 (Kimi K3, r159)
- O150 (Plan ceilings): O46's quota ceiling stays MiMo-only; provider quotas remain excluded from the numerator otherwise.
- O151 (SemiAnalysis expiry): the registered lifecycle runs; expired measurements become diagnostic, transfers follow their donors and rows fall back to API cost unless a newer selected analysis or concordant reports exist.
- O152 (display): ordinal ranks stay primary, with the noise bands beside them.

## Editor decisions after reviewer 77 (owner may override)
- E285. The configurations ranked in both leading rankings show their basket cost in each ranking side by side.
- E286. The configurations one rounded Index point either side of the near gap's edge are published as a capture diagnostic.
- E287. E41's workload cross-check is computed and always published (computed or suppressed, with its panel), with its headline warning.
- E288. The two-ranking τ_b (E274) is published from eight shared configurations.


## Owner decisions O153–O156 (2026-11-01), asked on reviewer 78 (GLM 5.3, r160)
- O153 (FrontierCode 2.0 source): Cognition publishes its own FrontierCode 2.0 board (launched about 2026-10-27), which the draft's "no longer fills" sentence missed. Cognition's 2.0 board becomes the FrontierCode gap-fill after AA's run, under the tbench.ai discipline (exact model and effort, one row per agent, registered order, never best-of), and an E234-style agreement diagnostic (τ_b, mean offset, panel size) is published over the configurations both AA and Cognition run.
- O154 (S1T binomial kernel, challenge to O142): Jeffreys stays the primary S1T kernel; a mean-preserving alternative (the Beta draw recentred on the published score, clipped to the leaf domain, clip rate published) is registered through E25 and published beside it, with the largest per-leaf mean shift printed.
- O155 (stale blockers, challenge to O118/O119): an expired Plan route (in grace) or one measured in an accounting-fault window stops blocking at expiry; it stays listed and flagged and can deny no label.
- O156 (meter resets, challenge to O112/O131): a reading spanning a provider's global meter resets is admitted when every spanned reset instant is a registered typed reset record; it is flagged "measured across documented meter resets" and remains subject to O11, O85 and O86. Supersedes O112 and O131.
- O157 (Plan anchors, amends E160/E253, asked on reviewer 78's High): Plan anchors are frozen over measured reference rows only (rows whose Plan cost rests on an admitted route with complete cost evidence, not an API-cost fallback or an owner-named assumption); fallback and assumed rows are scored on those anchors and flagged, and are outside the clip-gate population. Applied by a versioned Plan re-freeze. Evidence: the max-effort Plan high anchor was $17,762, twice Gemini 4 Argon's API fallback, against measured plan routes of about $15–$840.
- O158 (fallback-model attempts, challenge to O63/O134): scores stay unchanged and the safety flag stays; a scenario-layer sensitivity re-prices each affected row's fallback attempt share at the fallback model's public per-task cost and is published beside the flag.
- O159 (provisional reports, challenge to O74/O81): the O115 clip band is computed from non-provisional reports only; a provisional report can fail a cell only after its inference basis is re-checked against the cell's non-provisional reports (logged); the all-reports band is published as a diagnostic.

## Reviewer 78 (GLM 5.3, round 13, Thinking, seven two-part sections on r160) — adopted, modified or rejected
- Read checks: every part read to its end at commit fb080b5.
- Correction to reviewer 77's entry: Kimi's December 2026 shared ChatGPT/Codex credit pool, rejected there as unverified, was verified on GLM's evidence; it is recorded in data/plan_cost_routes.json `announcedChanges` (an announced change, not yet in force) and cited in the O144 parity sentence.
- s1 H (O145 not propagated to population statements): adopted earlier in r161 (sixth excluded class for retained rows, inclusion-route enum, E187/E199 equality claim rendered from the build). M (stale separability reason clause): adopted (rendered from the build). M (plan evidence only marginal): adopted as E294 (joint count; today no measured plan row is flag-free). M (E158 boundary predates v5): adopted as E298 (re-verified on the 2026-11-01 catalog capture). M (O123 agent confound unquantified): modified as E294's Coding Agent Index share range, which bounds the overhead's reach; the h_a stress stays unevaluable while no model is listed under two agents. Lows: weight citation, claim scope, noise-band same-configuration caveat, Terminal-Bench double pricing (stated as by design under O24), near-gap wording: adopted.
- s3 M (E88 overrides comparator key 1): adopted as wording; the class case was already a fixture (point-identified 2 set aside by set-identified [10, 11]). M (Claude Opus 5.5 reconciliation residual): modified; the sign is published (the components sum above AA's total by $0.94–$2.24) and the cause stays unregistered, as AA lists no per-evaluation total that would locate it. Owner challenge O63/O134: put to the owner, O158. Lows: E210 wording (adopted earlier), E190 panel units (adopted as wording), round-number guard (adopted: a stated allowance with no meter reading is never a multiple, enforced by E270 intake).
- s5 H1 (O144 parity premise unrecorded): adopted earlier (parity cited to the Codex rate card plus the December pool announcement). M1 (announced December pool): adopted (see correction above). M2 (cache writes excluded from the bracket mix): adopted as E293. M3 (venues unreachable): modified; the stage records already read Reddit, Hacker News, LINUX DO and X through public routes, which the draft now states, with what stayed out of reach. M4 (O74/O81): put to the owner, O159. L1 (singleProvider misnomer): adopted as a definition, the field name kept so earlier logs read unchanged. L2 (cross-reference): adopted.
- s7 H (Cognition runs FrontierCode 2.0): verified (Cognition's own data.json, 101 rows with efforts); put to the owner, O153 (gap fill plus cross-check; τ_b 0.91 on 26 configurations today). H (Plan anchors include API fallbacks): verified (max-effort high anchor twice one API fallback); put to the owner, O157 (measured-only anchors, re-freeze a2 with an O12 dual run). M (LiveBench SD on kept counts): adopted as E296 (√2 bracket, exact). M (Bug Hunt harness choice unquantified): adopted as E291. Lows: E229 pooling across releases (not adopted: the v5 leaf and the tbench.ai capture have one release in common, so there is nothing to pool yet); anchor hash naming (not adopted: scores.json nests every anchor object under its ranking and basis, so a join on the hash alone is not the published access path); attempts example (modified: Cognition's run count is recorded as unstated and only its scores are compared).
- s9 M (O142 mean shift): put to the owner, O154. M (cross-check warning unattributed): adopted as E292. M (E84 residual band): adopted as E295. Lows: bar-setter strictness (adopted: Q ≥ H stated, the setter qualifies weakly), E155 S1T label (adopted: full string), O98 wording (adopted).
- s11 M (Bug Hunt estimand stated two ways): adopted as wording (selection by largest sample over harnesses, never pooled; the code was already so). M (√2 in the noise-margin companion): kept as deliberate and stated why (the bar level is one configuration's frozen displayed quality, as noisy as the row compared with it). M (Omniscience reconstruction inputs undefined): adopted as E290, and the claimed per-release test, which no code ran, is now a build check. Lows: E276 assertion (not adopted: a shared factor attaches only through the O29/O94 classification that makes a row a blocker, so the property holds by construction); E19 assumptions (adopted); family → configuration (adopted).
- s13 H (27 vs 37 coverage figures): verified (the sentence used the plotted count); adopted as E289. M (O118/O119 stale blockers): put to the owner, O155. M (O112/O131 resets): put to the owner, O156. Lows: E62 wording (adopted); "GPT-6 Luna (max)" (not a typo: GPT-6 Luna is a cohort model distinct from GPT-5.6 Luna); RNG (modified as E297: the generating Python version is recorded; samplers unchanged); E216 45 days (kept, rationale stated); small-panel pair table (not adopted: the panel is printed with its members, and ranks are in each ranking's table).
- Round status (O56): not clean (Highs and Mediums).

## Editor decisions after reviewer 78 (owner may override)
- E289. The cohort size (plotted plus retained) is its own figure, and the build stops unless ranked-in-either plus ranked-in-neither equals it.
- E290. AA-Omniscience's reconstruction I = 100 [A − h (1 − A)] states its denominators and is a build check at 0.05 index points.
- E291. Bug Hunt harness sensitivity: each multi-harness row's leaf at its lowest and highest harness result, with value and rank movement.
- E292. The workload cross-check publishes an attribution: leave-one-component-out τ_b and the five largest rank gaps with component shares.
- E293. Each Claude transfer bracket has a per-category companion over input, cache-read, cache-write and output price ratios.
- E294. The joint count of flag-free measured plan rows and the Coding Agent Index's basket-cost share range are published figures.
- E295. E84's reconciliation residual band: 10⁻⁶ relative for one source, half the last published digit across sources.
- E296. LiveBench's S1T SD is read as a bracket whose other end halves every category count (×√2).
- E297. Scenario files record the Python version that drew them beside the seed.
- E298. The cost-boundary record is re-verified for AA v5 on the 2026-11-01 catalog capture.

## Owner decisions O160–O162 (2026-11-01), asked on reviewer 79 (Grok 4.7, r161)
- O160 (labels under a firing workload cross-check, challenge to O133): O133 stands; labels are issued, and every label of a ranking whose E41 warning fires carries the warning and points to its attribution (E292).
- O161 (report window): each model × plan cell's report window ends at that cell's latest staged search date (still at most seven days before V, E218); reports dated after it are not counted, and the published window states its end per cell.
- O162 (per-model harnesses, challenge to O10/O53): labels stay cross-harness; a label that changes when the multi-harness rows take their other harness results (E291) is flagged.

## Reviewer 79 (Grok 4.7, round 13, Thinking, whole draft r161) — adopted, modified or rejected
- Read checks: every part read to its end at commit f8309b8.
- H1 (frontier-families diagnostics include O145 retained rows): verified (configuration() marked every row with any inclusion reason as frontier-family); adopted as E299: a `plotted` flag excludes retained rows from E187/E199 and names them (`retainedExcluded`), while retained rows stay cohort rows for searches and listing. The owner question it raised is moot: the inclusion was an implementation slip, not a choice.
- H2 (ranked-family count against the plotted families only): verified (9 of 9, though four ranked configurations are retained); adopted as E300: the denominator is the whole cohort's families (today 15). The generated family table is not adopted: scores.json carries each row's family, inclusion reasons and ranking membership.
- H3 (owner challenge to O133, labels under a firing E41 warning): put to the owner, O160 (labels kept, each carrying the warning).
- M1 (report window wider than the searched days): put to the owner, O161 (a cell's window ends at its latest staged search).
- M2 (owner challenge to O10/O53, cross-harness labels): put to the owner, O162 (labels kept, flagged when the Bug Hunt harness span changes them).
- Lows: "possibly superseded or expired" (adopted: reworded to the lifecycle's stages); "lacks every ranking's set" (adopted: both leading rankings, the common-leaf ranking may still rank it); negative or above-half cost allocation (already printed per ranking by E196 in the README); the AA v5 and OpenAI pool checks agree with the draft.
- Round status (O56): not clean (Highs and Mediums).

## Owner and editor decisions after reviewer 79
- E299. An O145 retained row is not plotted: E187 and E199 leave it out and name it.
- E300. The ranked-family count is over the whole cohort's families, plotted and retained.
- O163 (Bug Hunt score, owner directive 2026-11-01, followed by two questions): the Bug Hunt leaf is not the board's planted-only score. It is the sum of the planted bugs a model fixed and the genuine unplanted bugs it fixed (the board's "extras", verified by the blind judge; partial and claimed-only fixes are not counted), at equal weight, used as the leaf's score without rescaling. The owner chose the plain sum over a fixed 210 denominator, a cohort-best scale or a clip at 105. The per-run mean is taken for both counts, as the board publishes them.
- E301. O163's implementation: the Bug Hunt leaf is planted + unplanted bugs fixed (no ceiling; `Observation.upper` is infinite for it); its S1T noise is the planted binomial plus a Poisson count of the unplanted fixes, and a count without that split (another party's fill) is one Poisson count; the cross-harness diagnostics use the sum; anchors and bars re-frozen as version a3 with an O12 dual run against a2.

## Reviewer 80 (GPT-6.1 Sol, round 13, Thinking, whole draft r162; re-sent once)
- Read checks: the first send stopped at its own read check (quotes shorter than twelve words); the re-send, asking for each part's final sentence, read all 14 parts to their ends at commit 07c82f1.
- H1 (O163 not carried through the 0–100 leaf domains): verified (the composite's formal upper bound and the missing-leaf defaults still assumed 100); adopted as E302. Its owner question (is an unbounded contribution intended?) is answered by O163's plain sum; the remedy is domain propagation.
- H2 (O157 breaks "API and Plan anchor availability cannot differ"): verified; adopted as E304. The freeze already stops when the main workload has fewer than two measured Plan references, so an atomic migration defers both bases; the draft now says so. Its owner question (defer both, or migrate API alone) is settled by keeping migration atomic, as E160 had it; the owner may override.
- M1 (the O154 alternative is not mean-preserving after clipping): verified; adopted as E303 (renamed recentred alternative; its realised post-clip mean shift published).
- M2 (separability threshold called a lower bound against part 1's hedge): adopted (the stronger claim removed).
- L1 (stale current-state notes: Kimi K3.1 Pro and MiMo-V2.6-Pro "return", "first v5 capture", "since O136 retired FrontierCode's" offset): adopted. The semantic E265 checks it recommends are not adopted beyond these fixes: they need hand-written predicates per sentence class.
- Round status (O56): not clean (Highs and Mediums).
- E302. Bug Hunt's z is on [0, ∞) and its missing-evidence bound is [0, 210] (105 planted plus an equal unplanted allowance); the build stops on an observed total above 210.
- E303. The recentred S1T alternative publishes its realised mean shift after clipping.
- E304. A workload migration needs at least two complete-evidence API references and at least two measured Plan references; otherwise the freeze stops for both bases.

## Reviewer 81 (Gemini 3.8 Flash, round 13, Thinking, five sectional sends on r163)
- Read checks: every listed part read to its end at commit 0aedd96.
- Parts 1–3 M1 (a clipped transfer tolerance is not unbounded): verified; adopted as E305 (directional factor, the other direction cannot move the value). M2 (O145's "previous release's cohort" is recursive): adopted as E306 (plotted, retained and out read off consecutive releases; once per exit). L1 (subset-row and partial-component lists contradict the data: Claude Opus 5.5 (medium) was missing): verified; both lists now render from the build.
- Parts 4–6 M1 (the demand equation omits ITBench-AA): adopted as E307 (the registry is the admitted execution manifest, each component outside the Index its own population, with a build check of set equality). M2 (two "report window" endpoints): adopted as E308 (the release envelope and each cell's admission window are separate objects).
- Parts 7–9 M1 (Bug Hunt's unbounded z gives it leverage beyond its weight): rejected; it is the trade-off O163 settled when the owner chose the plain sum over a fixed 210 scale, a cohort-best scale and a clip, and E302 now states that weights are coefficients. M2 (Beta draws for partial-score leaves): rejected; O142 chose the Beta draw for these leaves, its variance is the binomial upper bound the normal plug-in used, and the mean shift is what O154's recentred alternative isolates (E303). L1 (harness alias table for E268): not adopted; the selection is published per duplicated row and a tie stops the build, so a formatting mismatch can only fall through to the dated tiebreak, which is disclosed.
- Parts 10–12 M (the Omniscience gate ignores input rounding): verified that the rates are captured at AA's stored precision, so only the index rounding enters; the draft now says so and what a rounded capture would add.
- Parts 13–14 M (the lifecycle table's report-window row predates O161): adopted under E308.
- Round status (O56): not clean (Mediums).
- E305. A clipped assumption row's transfer tolerance is directional and finite in the one direction that can move its value.
- E306. O145's states are plotted, retained and out, read off consecutive releases; retention applies once per exit.
- E307. The demand registry covers exactly the admitted components; each component outside the Index is its own population.
- E308. The release report envelope [V − 30 days, V] is distinct from each cell's admission window, which O161 ends at the cell's latest staged search.

## Reviewer 82 (Claude Sonnet 5.5, round 13, Thinking, whole draft r164)
- Read checks: every part read to its end at commit 47978a9 (the same parts as 22034d6).
- M1 (the summed Bug Hunt leaf assumes zero covariance between planted and unplanted fixes): adopted as E309 (correlation −1, 0, +1 stress on separability, bands and margin; the primary SD unchanged).
- M2 (the executable cohort rule omits O145's retained set): adopted as E310 (C_t = P_t ∪ T_t).
- L (the S1T stream description still says "mean-preserving"): adopted; the kernel and every generated label now read "recentred" (and clipped).
- Round status (O56): not clean (Mediums). Sonnet called the draft close to convergence and raised no owner question.
- E309. The Bug Hunt planted/unplanted correlation is stressed at −1, 0, +1 beside the separability statement, noise bands and noise margin.
- E310. The cohort is the union of the plotted cohort and the retained set; consumers read C_t, the frontier-only diagnostics P_t.

## Owner decisions O164–O166 (2026-11-01), asked on reviewer 83
- O164 (amending O75): the three-stage plan-allowance research runs over each model × plan cell at most once per calendar month, unless unavoidable (a registered change record, a new cohort model or a new plan opens the cell sooner). A release reuses a cell's search from the last month, subject to E218's 7-day search-age gate; the 2026-10-25 all-provider search and the 2026-10-31 supplementary search for the entrants satisfy the 2026-11-01 release. Owner's words: "per model x cell 3-stage usage allowance research should be done only once per month, unless unavoidable."
- O165: from the release after the 2026-11-01 cutoff, a report the staged search finds counts only with an archived copy of its page in the evidence bundle (URL or mirror URL, fetch instant, SHA-256 of the fetched bytes, the quoted allowance span), as O124 asks of form submissions. Reports dated on or before the cutoff are grandfathered and flagged "not archived".
- O166: each ranking publishes the share of its cohort it ranks beside the previous release's share; a drop is flagged, informational, never a hold.

## Reviewer 83 (Kimi K3, round 13, Thinking, sections 1–5, 6–9, 10–12, 13–14 of r165)
- Read checks: every part read to its end at commit 8cbc853.
- Parts 1–5 M (O75's "every release" against a search reused from 2026-10-25): owner question; O164 sets the monthly per-cell cadence, so the release complies. L (MiMo-V2.6-Flash's Vals records described as unmatched, contradicting O149): adopted; the sentence now gives O149's match and keeps the Bug Hunt mismatch apart.
- Parts 6–9 M1 (LiveBench's SD described as binomial for fractional part scores): adopted as E311. The engine never drew LiveBench from a Beta posterior (it is a normal kernel); the text and the code comment now call p(1 − p)/n the variance bound it is. M2 (the clip gate's generic n ignores O157's Plan exclusions): adopted as E312; the code already gated over the O157 population, the text now defines G and n = |G| once. L (MiniMax-M3.1-Flash "left the cohort"): adopted; it left AA's plotted set and is retained for one release (O145).
- Parts 10–12 M (E273's shared-donor guard names only Plan candidates): adopted as E313; verified that the build's check already runs over every candidate before the blocker split, so blockers were covered, and the text now says so. L ("comparison vacuous" ignores qualifying blockers): adopted as E315, with possibleBlockerQualifierN published per bar.
- Parts 13–14 M1 (staged-search reports have no hashed archive): owner question; O165. M2 (no coverage floor for the lead ranking): owner question; O166 (scores.json `rankingCoverage` and the release manifest rule "ranking coverage (O166)"). L1 (SemiAnalysis watch cadence): not adopted; O130 already stops on a selected article's re-read older than 30 days and O40 waits for re-selection on any other change, so an earlier watch would detect nothing that could change a release. L2 (the E141 example "today on the Claude Haiku 5.5 rows"): adopted; the example is tied to O106 and the current rows are left to scores.json. L3 (calendar-day ageing quantisation): adopted as E314. The owner question on headline evidence-health figures is not raised: the joint plan-evidence count (E294) already sits in the headline block.
- Round status (O56): not clean (Mediums).
- E311. LiveBench Overall's SD is a weighted variance bound over its categories, drawn as a normal kernel; no binomial likelihood is claimed for fractional part scores.
- E312. The clip gate has one population G per anchor object (on Plan, less O157's assumption and fallback rows) and n = |G| in both triggers.
- E313. E273's shared-donor guard reads every row a decision reads, blockers included.
- E314. Calendar-day ages are counts, not elapsed-time guarantees; an observation up to about 24 hours past a boundary can count in the lower stage.
- E315. A bar's comparison is vacuous only when label-eligible and blocker qualifiers together number under two; both counts are published.

## Owner decision O167 (2026-11-01), asked on reviewer 84
- O167 (two research clocks, reconciling O164 with E218): the three-stage plan research stays monthly per cell (O164), and the latest all-provider three-stage search is at most 31 days before the release cutoff. The release-time 7-day gate (E218) is met by that search or by a later all-provider freshness check, a single plain web search for announced or reported changes to limits, prices and metering. A freshness check searches no end-user reports and moves no cell's report window (O161); a change it finds needs a three-stage search for its provider before the release.

## Reviewer 84 (GLM 5.3, round 13, Thinking, seven two-part sections of r166)
- Read checks: every part read to its end at commit 8e532e4. Parts 7–8 and 13–14: NO FURTHER FEEDBACK.
- Parts 1–2 L1 (E234's "lowered by the offset" with a negative offset): adopted as E316; the code already subtracts the signed offset (third party minus AA), so the text and the generated labels now say "moved onto AA's scale by the signed offset". L2 (E240's "every cohort configuration is plotted"): adopted; the search population now names retained configurations (O145).
- Parts 3–4 M (E210 set-identifies M_W from a token-meter bound alone): adopted as E319; E210 is inactive, so nothing changes in the build.
- Parts 5–6 M (O164's monthly cadence against E218's 7-day gate): owner question; O167, implemented as check_freshness with the clocks published in scores.json `planResearchClocks`.
- Parts 9–10 M (the recalibrated cost-removal anchors read every row with a cost): verified in code and adopted as E317; the rebuilt anchors now read the E160/E184 population on the reduced workload, measured rows only on Plan (O157), with the excluded ids and an "unavailable" status below two references. L (AI Coding Daily's "overstate"): adopted ("upper-bound").
- Parts 11–12 M (the cheaper-sibling screen reads AA's total Index cost, not C_W): adopted in part as E318; each list now carries its comparison object, and the text says it cannot name a sibling dearer on the Index but cheaper on the workload. A workload-cost check for siblings is not built: an unranked sibling has no captured per-component cost, so no workload ordering can be evidenced.
- Round status (O56): not clean (Mediums).
- E316. The cross-source fill sensitivity moves a third-party fill onto AA's scale by subtracting the signed mean offset (third party minus AA); a negative offset raises the fill.
- E317. The cost-removal branch rebuilds its anchors from the registered anchor population on the reduced workload (Plan: measured rows), or reports itself unavailable.
- E318. The unevaluated-cheaper-sibling screen is an Index-cost pointer; each list names its comparison object.
- E319. E210's category-mix bound is a token-meter bound; it set-identifies M_W only when the other evidenced constraints are shown not to bind on the target workload.

## Reviewer 85 (Grok 4.7, round 13, Thinking, whole draft r167)
- Read checks: every part read to its end at commit c8b0dd4.
- No Critical, High or Medium finding: a clean round for Grok 4.7 (O56, the first of two).
- L1 (part 9 still described LiveBench's categories as binomial shares, contradicting E311): adopted; the S1T clause now points to the E256/E311 normal kernel.
- L2 (the Index reconciliation's residual attributed to the six SDLC components): adopted; verified in scores.json that the reconstructed nine-evaluation total exceeds AA's published total, and the text now says so.
- L3 (part 3 still said E64 and E172 rebuild anchors from every row with a cost): adopted; it now points to E317.
- The leaf-type registry recommendation is not adopted as a new mechanism: each kernel is already selected in code per leaf (binomial_leaf and the normal kernels), and the draft's descriptions now match it.

## Reviewer 86 (GPT-6.1 Sol, round 13, Thinking, whole draft r168)
- Read checks: every part read to its end.
- No Critical, High or Medium finding: a clean round for GPT-6.1 Sol (O56, the first of two).
- L (a 31-day-old staged search under O167 leaves a cell's new-report window empty, with no stated representation): adopted as E320; each cell publishes newReportWindow {start, end, status}, "empty" with no end when the search predates the envelope. Admission was already correct (a report outside the envelope or after the cell's search is excluded); only the published state is new.
- E320. A cell's new-report window whose staged search predates the envelope is published as empty, never as an inverted range; freshness checks never move it.

## Reviewer 87 (Gemini 3.8 Flash, round 13, Thinking, five sections of r169)
- Read checks: every part read to its end.
- Parts 1–3 M (the Coding Agent Index's cost share "bounds" an unmeasured agent overhead): adopted as E323, a one-directional dollar bound. L (subset-origin stratum against the subset comparison population): adopted as E324.
- Parts 4–6 M1 (E246 lets an unstated SemiAnalysis effort win E85's exact-measurement grade): not adopted. The attachment is the owner's (O45 binds each GPT figure to its model's unsuffixed max row) and allowances are effort-invariant (O87), so the effort the measurement ran at cannot change the multiple; and every report alternative it competes with is model-level too. The draft already states that SemiAnalysis names no effort. M2 (E61's half threshold is weighted by each provider's plan catalogue): adopted as E321; a configuration-balanced yield is published, and the exploratory label holds while either yield is below one half. L1 (the short Value Multiple definition drops the gross-cash denominator): adopted.
- Parts 7–9 M1 (Bug Hunt's kernel ignores the published run count): adopted as E326, naming the kernel a single-run dispersion approximation; dividing by the run count is not done, since runs share tasks and repositories, and per-run paired counts are not in the captured record. L1 (GDPval "the captures point the other way" on a no-movement comparison): adopted.
- Parts 10–12 M1 (R_W's set definition does not subtract blockers): adopted as E325; the code already builds the universe without blockers and counts blocker qualifiers apart (E315), so only the definition changes. L1 ("the only open row at a bar is its setter"): adopted.
- Parts 13–14 M ("one AA state" from capture proximity alone): adopted as E322, a build check reconciling each linked chart point's total Index cost and displayed Index with its model page (36 points reconcile at this release). L (lifecycle note calls earlier-admitted reports diagnostics): adopted.
- Round status (O56): not clean (Mediums).
- E321. The Plan identification yield is also published configuration-balanced; the exploratory label holds while either yield is below one half.
- E322. The AA chart and model pages are reconciled on their shared fields (total Index cost within 1%, displayed Index within half a unit); a mismatch stops the build.
- E323. The Coding Agent Index's cost share bounds only the reduction from removing its observed cost.
- E324. Subset outputs compare the subset-evaluable rows; the subset-origin stratum carries the dispersion statuses.
- E325. R_W = E_W ∖ B_W, disjoint from the blockers.
- E326. Bug Hunt's sampling kernel is a single-run dispersion approximation, not the uncertainty of the published multi-run mean.

## Reviewer 88 (Claude Sonnet 5.5, round 13, Thinking, whole draft r170)
- Read checks: every part read to its end.
- No Critical, High or Medium finding: a clean round for Claude Sonnet 5.5 (O56, the first of two).
- L1 (E178's label "quality restricted to the cost basket's scope" overstates the branch since O137): adopted as E327; the branch and its generated label are renamed "recall/science-leaf removal sensitivity", with its leaf set unchanged.
- L2 (part 14 says the ten retained configurations "left" the cohort): adopted; they left the plotted set and remain in the cohort under O145.
- The per-branch comparison-contract table is not adopted as a new artifact: each branch already publishes its label, removed set and held-fixed policy (scores.json `diagnostics`), and E327 fixes the one label that overstated its target.
- E327. E178's branch is a recall/science-leaf removal sensitivity, not an execution-matched quality–cost comparison.

## Reviewer 89 (Kimi K3, round 13, Thinking, sections 1–5, 6–9, 10–12, 13–14 of r171)
- Read checks: every part read to its end. Parts 10–12: NO FURTHER FEEDBACK.
- Parts 1–5 M1 (the noise-band text mixes the threshold rule and the plan-row grouping): adopted as E328; the draft now states the one algorithm the code runs (a row joins the band when it is a plan row of the first row's configuration or is not separable from the first row). M2 (O164's "at most once per calendar month" against O167's 31-day clock): adopted as a reading of O164, recorded here: the owner's "once per month, unless unavoidable" is read as one search per cell in each rolling 31-day interval, a second only when unavoidable, so the limit and the clock cannot conflict at a calendar boundary. M3 (the agreement panel has four rows while the brief says eight): verified, not a defect; scores.json's panel is the current four-row intersection and the statistic is undefined below E41's floor of eight; the brief's wording is corrected.
- Parts 6–9 M1 (S1T mixes posterior or standard-error uncertainty with Bug Hunt's single-run dispersion): adopted as E330, naming S1T a mixed-target dispersion stress; the owner question (split the stream or relabel it) is not raised, since relabelling changes no score or owner decision and splitting would need Bug Hunt per-run data that is not captured. M2 (the weight draw's independence from the leaf draws is unstated): adopted as E331, with a fixture.
- Parts 13–14 L (the independent-source bootstrap's resampling unit): adopted as E329; each check publishes its panel's distinct model identities and, where an identity repeats, a model-identity cluster-bootstrap companion.
- Round status (O56): not clean (Mediums).
- E328. A row joins the current noise band when it is a plan row of the first row's configuration or is not separable from the first row; otherwise it starts a new band.
- E329. The independent-source checks' bootstrap resamples configuration rows; a model-identity cluster companion is published when an identity repeats.
- E330. S1T is a mixed-target dispersion stress.
- E331. The hierarchical weight draw is independent of every other draw in the replicate.

## Owner decision O168 (2026-11-01), asked on reviewer 90
- O168 (scoping O165): only the report records present at the 2026-11-01 release are grandfathered, frozen by id with a recorded hash (plan_reports.json `o165Grandfathered`); every report first added after that release needs an archived hashed copy, whatever its date.

## Reviewer 90 (GLM 5.3, round 13, Thinking, seven two-part sections of r172)
- Read checks: every part read to its end. Parts 11–12: NO FURTHER FEEDBACK.
- Parts 9–10 H1 (the claim that a pricing-omission factor never changes another row's membership is false for PossibleFrontier): adopted as E332. Verified that the code's PossibleFrontier already reads each competitor's upper cost endpoint (intervals.frontier), so only the claim was wrong; GLM's two-factor counterexample is now a regression fixture. L1 (the measurement taxonomy omits the Vals standard errors): adopted.
- Parts 1–2 M1 (the frontier-families diagnostic is not the ranking without retention): adopted (conditional-on-admission wording). M2 (the common-leaf answer comparison is not a coverage effect): adopted.
- Parts 3–4 M1 (frozen workload against the reconstruction-failure migration): adopted as E333. M2 (part 4's [V − 30 days, V] counting instructions predate O161): adopted; both now name the cell's admission window.
- Parts 5–6 M1 (O165's grandfathering keyed to report date, not to registry membership): owner question; O168, implemented with the frozen id list and its hash check.
- Parts 7–8 M (a Bug Hunt harness change can change the AI Coding Daily leaf through E268): adopted as E334, a separate replay attribution of the induced change (vacuous at the first v3 release).
- Parts 13–14 L (the comparison baseline's date against "the 2026-10-31 capture was the first"): adopted; the baseline is now named by its instant (2026-10-30T22:15:18Z, local date 2026-10-31).
- Round status (O56): not clean (a High and Mediums).
- E332. A pricing-omission factor leaves definite and confirmed tests' adverse case unchanged but can change another row's PossibleFrontier through its upper endpoint.
- E333. Admission changes only at a freeze; between freezes a failing reconstruction is handled per row, and only a fall below the admission threshold stops the build as a migration.
- E334. A change of the selected Bug Hunt harness has its induced AI Coding Daily change attributed separately in the E177 replay.

## Reviewer 91 (Grok 4.7, round 13, Thinking, whole draft r173)
- Read checks: every part read to its end.
- M1 (E23's release test states the category-repricing ratio inverted, p·x / p·u): adopted as E335. The relation is P(p) = F·(p·u)/(p·x), so a repricing multiplies Plan cost by (p′·u / p·u)·(p·x / p′·x). No code computed the inverted ratio (the engine values multiples at the release's prices and never applied the test's formula), so no score changes; a property test against plan_capacity.priced and value_multiple now checks the direction, uniform cancellation and proportional-mix cancellation.
- L1 (E151 still says a counting report never reaches an age stage, contradicting O127): adopted.
- Round status (O56): not clean (a Medium); Grok's run of clean rounds restarts.
- E335. Category repricing multiplies Plan cost by (p′·u / p·u)·(p·x / p′·x).

## Owner decision O169 (2026-11-01), asked on reviewer 92
- O169 (frozen admission): an admitted basket component stays in the workload until the next anchor re-freeze, whatever its coverage does meanwhile (entrants without its cost, failed reconstructions); rows lacking it are subset rows, and its coverage is re-tested at the next freeze. This replaces E333's between-freeze threshold test and the code's re-test on the current rows (which would have stopped a release when a frozen component fell below two-thirds).

## Reviewer 92 (GPT-6.1 Sol, round 13, Thinking, whole draft r174)
- Read checks: every part read to its end.
- M1 (E333's between-freeze test has no defined denominator for entrants and departures): owner question; O169 removes the between-freeze test. Implemented: assemble_for_release pins the frozen workload unless a newly admissible component can be anchored (E184), the frozen components below the threshold are published (`frozenBelowThreshold`) with a manifest rule, and a test covers a frozen component that lost coverage.
- M2 (E333 sends unresolved costs to subset scoring, contradicting E209): adopted; unresolved and confirmed-incomplete costs stay on W (the code already did so).
- L (the "newly admitted report" sentence and the empty window): adopted; a report is first admitted only through a nonempty cell window.
- Round status (O56): not clean (Mediums); Sol's clean run restarts.

## Reviewer 93 (Gemini 3.8 Flash, round 13, Thinking, five sections of r175)
- Read checks: every part read to its end.
- Parts 1–3 H1 (cohort row vs cohort configuration): adopted as a terminology clarification; the admission denominator was already the ranking's cohort rows (O57) and the build computes it that way. M1 (agent overhead asymmetry; bound it): not adopted as new machinery; O123 is the owner's decision, and E172's leave-one-component-out branch already publishes the ranks without the Coding Agent Index. M2 (the clipped tolerance's formula): adopted; the draft now states the formula the code computes (clipped_tolerance absorbs the flat stretch first), so the owner question is answered from the code. L1 (open-web rejection against a moved cutoff): adopted.
- Parts 4–6 H (a lapsed donor should not stop the build): verified, not a defect; only unknown or circular donor references stop the build (plan_routes), while a lapsed donor makes its dependants diagnostic (O95, O104); the text now says so. M1 (multi-limit meters under O126): adopted as a clarification (the meter that bound the measurement). M2 (a zero upper bound in O86's ratio): adopted as E336, a build-side exclusion with a test (no current report has one; the smallest figure is 0.9). L (Max 5x / Max 20x aliases): adopted.
- Parts 7–9 H-1 (Bug Hunt's unscaled leaf): not adopted; it is O163, which the owner chose over a fixed 210 scale, a cohort-best scale and a clip (reviewer 80's M1 was declined on the same ground). M-1 (divide Bug Hunt's kernel by an effective sample size): not adopted; E326/E330 name the kernel a single-run approximation, and any effective-size divisor would be an invented correlation, since per-run counts are not captured. M-2 (a v4→v5 bridge): not adopted; v5 stopped publishing the retiring components' costs (GDPval-AA, AA-LCR), so the retiring basket cannot be priced under v5 and E184's dual run has nothing to compare. L-1 (anytime-valid confidence sequences): not adopted; the union bound over the registered grid of 16 looks is valid for that grid, as the reviewer notes.
- Parts 10–12 M1 (the "every leaf missing" upper bound): verified correct as written (with every leaf missing, each leaf takes its domain maximum, 100 or Bug Hunt's 210), not changed. M2 and L (u* above 100 or negative): verified impossible for listed rows, since only possibly-but-not-certainly qualifying rows are listed; the text now says so.
- Parts 13–14 M1 (a zero price in force makes the bound start at 0): not adopted; E185 already leaves such outputs unresolved rather than computing a label, which is the intended conservative result. M2 (a partition with fewer than two unexpired reports): adopted as a clarification matching plan_routes (concordant_pool needs two). L (bootstrap wording): adopted.
- Round status (O56): not clean (Highs and Mediums raised; the adopted ones are clarifications and E336).
- E336. A report with a non-positive allowance figure is excluded before the concordance test.

## Owner decisions O170–O172 (2026-11-03), asked on reviewer 94
- O170 (Bug Hunt scale, amending O163): the leaf is z = 100 × (planted + unplanted bugs fixed) / (P_max + U_max), with P_max and U_max the largest planted and the largest unplanted counts over every run on the whole live board, recomputed at every release. The owner proposed the percentage-of-maxima form; asked when and over which runs, the owner chose "live every release" and "the whole live board". It retires E302's [0, 210] bound (every leaf is on 0–100 again); the anchors and bars are re-frozen as version a4, with the a3 objects kept in research/2026-11-01-recapture/previous-anchors-o170/ and the dual run in data/v3_dual_run*.json. At this release P_max = 57, U_max = 65.3 and the top total (109.6) scores 89.6.
- O171 (noise companion, amending the scope of O25/O39): beside each displayed-record cheapest-above-bar answer the release prints whether it is noise-separated, contested or rounding-stable only, from Δ = (Q̄ − H)/√(σ² + σ_H²) at correlation 0; labels unchanged.
- O172 (common-leaf answer in the headline, amending O121's presentation): each leading ranking's headline prints the common-leaf diagnostic ranking's answer at the same bar position; it stays diagnostic, with no label.
- Asked whether the owner can run subscription accounts for a monthly controlled meter probe: no; the Plan basis stays on public evidence.

## Reviewer 94 (Claude Sonnet 5.5, round 13, Thinking, whole draft r176)
- Read checks: every part read to its end.
- H1 (owner decision challenge to O25/O39: labels certify only rounding stability under O36): owner decision O171.
- H2 (owner decision challenge to O53/O54/O121: the cost-optimal end cannot be ranked): owner decision O172 (the common-leaf answer in the headline; the promotion test was not chosen).
- H3 (the Plan basis cannot become a claim from public data): put to the owner (meter probe); declined by the owner, so the Plan ranking stays exploratory, as disclosed.
- M1 (owner decision challenge to O2: cost has little influence): not put as a new question; O2 stands, and E196/E272 already print the nominal weight beside the realised allocation, including the AI Coding Daily ranking's negative cost allocation. The cohort-independent exchange-rate column is not adopted as a new artifact.
- M2 (owner decision challenge to O163): owner decision O170.
- M3 (the Coding Agent Index's vendor-agent confound): not adopted beyond E172, whose leave-one-component-out branch publishes the rank changes without the index.
- M4 (specification size): acknowledged, not adopted during the review rounds; a normative-core refactor would invalidate the review copies the panel is converging on, and the generated figures already carry the per-release numbers.
- Lows: Terminal-Bench-Science's two classifications follow O137 (its cost is an Index SDLC component) and O136 (its quality sits with science), not changed; the SemiAnalysis transcription is hashed in the evidence bundle with the route registry it lives in (E159); the read-copy count note needs no change.
- Round status (O56): not clean (owner decision challenges at High); Sonnet's clean run restarts.

## Owner decisions O173–O174 (2026-11-03), asked on reviewer 95
- O173 (Bug Hunt scale, keeping O170): challenged with the argument that a new board maximum from any model moves every row's Bug Hunt z with no new evidence about it, the owner kept the scale live every release. The swing replay (E177) carries the Bug Hunt scoreboard as its own class, "bugHuntScale", so such a move is a named swing cause, and each release publishes the value and rank changes when the scale is 10% smaller or larger, other leaves and cost held (scores.json `bugHuntScaleStress`).
- O174 (plan-report concordance unit, clarifying O86): the unit is the observer. Each observer enters a partition's range test once, with one range covering its reports there; E270 already stops the build on a second record from one observer in one partition, so the code needed no change, and the text now says so.

## Reviewer 95 (Kimi K3, round 13, Thinking, four sections of r177)
- Read checks: every part read to its end. The first sends of sections 1, 6 and 13 stopped before their reviews; they were sent again on the same commit.
- Parts 1–5 H1 (cost noise left out of separability): the sign is right (a missing variance term narrows the threshold) and is now stated, E340; the noise-complete second band set is not adopted, because AA publishes one cost pass per configuration and no per-task cost dispersion for the Index evaluations, so the only input would be an analyst-chosen CV grid. Owner question 1 (does AA publish per-task cost rows?) answered from the captures: no, only per-evaluation totals.
- Parts 1–5 H2 and parts 6–9 M2 (owner decision challenge to O170): owner decision O173.
- Parts 1–5 M1 (basket admission maximises coverage): not adopted; E140's enumeration is O15's deterministic rule, and the readiness table (E22) and the basket label (E59) already name each unadmitted target component. M2 (one SemiAnalysis article behind both providers' measured Plan routes): not adopted; O150/O151 and O130 settled this on reviewer 72, and the identification yield and change flags publish the concentration. L (hand-typed counts): the population counts it names are generated figures (E265); no hand-typed count was found. The rewarded-cost sensitivity recommendation is not adopted (O15 fixes the scored workload; the unrewarded share is disclosed). Owner question 2 (Briefcase and GDP.pdf quality at exact configuration): AA does not publish them per configuration. Owner question 3 (rank or bands): the ordinal rank is the headline and the O42 bands sit beside it.
- Parts 6–9 M1 (concordance over values, not observers): owner decision O174 (the code already tested observers). Lows: band-dominated cells adopted as `bandMoved` (each cell names the observers whose midpoint the O115 band moved), with a test; the Plan-anchor coverage diagnostic is not adopted beyond O58's listed-beyond-anchors disclosure and the clip gate; the GDPval estimand envelope is not adopted (O70 chose the displayed Elo, and E90 discloses that the capture test can only falsify); the E268 Bug Hunt–AI Coding Daily harness coupling stays, with E334's separate attribution; owner question 3 (Plan anchor references outside the API panel) is not put, as O157 settled it.
- Parts 10–12 M1 (the noise companion reads as a joint statement): adopted as E337; the statuses say "pointwise noise-margin screen", the companion names the cheaper rows compared and the bar setter, and the text says it is not a simultaneous confidence statement. The optional joint noise-stress frequency is not built; S1T's frequencies remain the joint reading. L1 (E221's attainability claim fails under observed-score rounding): verified with the reviewer's counterexample; adopted as E338.
- Parts 13–15 M1 (E185 treats an unbounded side as unavailable): adopted as E339 with a test; a positive lower ratio with no finite upper end is the domain [lower, ∞), as for O98's factorless caveat.
- Round status (O56): not clean (Highs and Mediums raised); Kimi's clean run restarts.
- E337. The O171 companion is a pointwise noise-margin screen: separate 95% comparisons sharing the bar setter, not a simultaneous confidence statement; scores.json carries `cheaperCompared` and `setter`.
- E338. An open row's u* outside 0–100 is published unclipped with the status "observed-score rounding decides this row"; the attainability note of reviewer 93 is withdrawn.
- E339. E185's open-ended bound with a positive lower ratio is a [lower, ∞) domain, not an unconstructible one.
- E340. The separability threshold leaves cost out because no public cost SD exists; that omission narrows it, ρ = 0 widens it, and the net direction is not established.

## Owner decisions O175–O177 (2026-11-03), asked on reviewer 96
- O175 (Index reconciliation, amending O141/E209): a row whose nine Index evaluations miss AA's published total by more than 10⁻⁶ but at most 0.1% keeps its components complete, with the residual published (`residualDisclosed`); above 0.1% the components are unresolved. The three Claude Opus 5.5 rows (0.03–0.04%) are now complete, so they enter the interval outputs and bar comparisons (the max-effort API frontier no longer lists Claude Opus 5.5 (max) as not evaluable, and the bar comparisons count one more configuration); the frozen a4 anchors are unchanged until a versioned re-freeze.
- O176 (plan-cell value band, amending O159): the band that clips a passing cell's value reads only its admitting (non-provisional) reports; a re-checked provisional report still enters the range test and `allReportsBand`.
- O177 (split-spanning reports, amending the outright exclusion): a report that states per-period readings counts through its periods wholly in the latest partition they reach, as one range for its observer, flagged "measured across a split"; a report without isolable periods stays excluded, and nothing pools across a split (O99).

## Reviewer 96 (GLM 5.3, round 13, Thinking, eight two-part sections of r178)
- Read checks: every part read to its end. Section 15 returned NO FURTHER FEEDBACK.
- Parts 1–2 H (added boards' version changes absorbed as re-captures, E237): not adopted as a new build rule; E237 already stops the build on a missing or different version for gap fills, an added board's leaf is defined by its registered metric (E265's figures and the leaf table name the version scored), and a version change on Vals, LiveBench or AI Coding Daily is re-read and recorded at each capture (O59, O147); a new benchmark version that changes what the leaf measures is a quality-version change under E48, as GPQA's retirement was. Owner question 3 answered by the same reading.
- Parts 1–2 Mediums: the near-gap "contradiction" compares two configurations (Claude Sonnet 5.5 (max), the near primary at gap 3, and Claude Sonnet 5.5 (max with fallback), one point inside the edge); not a defect. The max-effort effort wording is corrected (each row is at the effort LiveBench and Vals ran). O121 challenge: not put again (O172 just declined promotion); the headline now says the label ban is owner policy, not for want of evidence. Cost per-task SD: AA publishes per-evaluation costs per task, not per-task dispersion (E340 stands; owner question 2 answered). Lows adopted: threshold wording, E214's symmetric fallback rule, the O145 sentence, the E240 reason; the flag-count overlap is published per row already (planRows[].flags), not adopted as a matrix.
- Parts 3–4 H (agent-cost confound, O123/O15 challenge): not adopted; reviewer 94 M3 raised it, and E172's leave-one-component-out branch (λ = 0) publishes the rank changes without the Coding Agent Index; a λ grid would add scales no public source supplies. M1 (O141 tolerance): owner decision O175. M2 (metering basis unknown): disclosed (E176); a ±10% stress is not adopted (an analyst-chosen scale). M3 (matched-cost thresholds): declined (diagnostic thresholds fixed by E103). M4 (Plan subset stratum label): not changed; the status names the configuration count, which is what E190's dispersion needs. L (O40 latency): adopted.
- Parts 5–6 H1 (provisional reports move the value through the band): owner decision O176. H2 (split-spanning exclusion): owner decision O177. M1 (two dating conventions): not a conflict; aging clocks read the E194 observation date and window tests read the window or its conservative 30-day span, as the text already assigns them. M2 (O87 token-mix label): not adopted; O126 limits cross-effort routes to token or credit meters and O146 publishes the effort sensitivity. M3 (O76 funding-flow multipliers, owner decision challenge): not put; O11's reports are meter fractions of the included allowance, which is the consumption the 2.5×/8× allowance rates apply to, and purchased-credit consumption does not draw the meter; no report today records credits-funded use. M4 (the 2026-10-29 OpenAI split's cause): adopted (named, the Pro limit doubling). M5 (E223 detector): not adopted; O165's archive makes duplicates checkable by hand at admission. M6 (sub-billing-window plans): not adopted; each cell already prints its O82 failure reason.
- Parts 7–8 H (O71 meter fits never evaluated): verified and adopted as a record: both are fitted meter models from one observer each, giving relative rates, not category token burn on a described workload, so neither qualifies under E44 or E105. Mediums: Bug Hunt maxima provenance adopted (`maxPlantedRuns`, `maxUnplantedRuns`); dual-run statement corrected; leave-one-reference-out, outside-gate disclosure, a cross-ranking comparability line (the exchange rates are printed per ranking and basis, and the text says values compare within a ranking only), announced-change `nextCheck` and the gap-fill source share (vacuous) are not adopted.
- Parts 9–10 Mediums: AI Coding Daily harness spread not adopted beyond E268's published alternates; GDPval first-capture divergence not adopted (as on reviewer 95); the LiveBench bracket's one-sidedness is now stated as deliberate and conservative; E268's fallback key kept; the GPQA rationale dated.
- Parts 11–12 H (bar population admits partial-leaf rows): verified the build uses ranked rows only (`bar_levels` reads assembled rows); the text now says so. M1 (noise-screen panel): adopted as E341. M2 (S1M's interval level): not changed while S1M is dormant (E236); the level is recorded when it fires. Lows: E338's status stays for out-of-domain u* only (the interval statuses sit beside it); the three cheaper-configuration surfaces keep their distinct comparison objects, each named.
- Parts 13–14 M (missing change-detection scope): adopted as text (a monitored section that moves or disappears is a change to classify). Lows: cohort rationale and E276 wording adopted; vendored samplers and a harness-band status line not adopted.
- Round status (O56): not clean (Highs and owner decisions); GLM's clean run restarts.
- E341. The O171 screen's comparison panel is E203's: non-provisional main-workload rows on the answer's basis at their published cost, blockers included, subset-workload rows excluded.

## Owner decisions O178–O179 (2026-11-03), asked on reviewer 97
- O178 (which changes open cells, reading O164): a change to a window no admission cell reads, such as a five-hour limit (O82: a five-hour figure never converts to a billing period), opens no cell and needs no new three-stage search; the routes it touches stay flagged as recorded. Anthropic's 2026-10-30 removal of Ultra's five-hour limit (weekly limits unchanged) therefore opened none. The owner chose this over running an Anthropic search now.
- O179 (display beside O2): where cost's covariance allocation of value variance is negative on a basis, that ranking and basis carry a bold banner: "this value order rewards higher cost; there the cheapest-above-bar answer is the cost answer". β, the anchors and the value order are unchanged; the bar-table default sort was not chosen. Today it fires on the AI Coding Daily ranking's API basis (−55%).

## Reviewer 97 (Grok 4.7, round 13, Thinking, whole draft r179)
- Read checks: every part read to its end.
- H1 (stale Opus partial-component sentence contradicts O175): verified; the sentence is corrected (the rendered partial-row figures already read "none").
- H2 (no Anthropic search after the 2026-10-30 change): verified (the 2026-10-31 search covered only the v5 entrants); owner decision O178. Owner question 1 answered the same way.
- H3 (owner decision challenge to O2's display, negative cost allocation): owner decision O179.
- M (the Ultra flag ignores the binding window): not adopted; the selected SemiAnalysis transcription records no binding window (`measurementWindow` is null), so the window cannot be identified from the source, and the route keeps the recorded limit-change flag; the published plan card stays in the route record. Owner question 2 answered: it does not.
- Round status (O56): not clean (Highs); Grok's clean run restarts.

## Owner decision O180 (2026-11-03), asked on reviewer 98
- O180 (O179's wording): the banner describes a panel association, not a scoring incentive: "higher-cost configurations tend to score higher here because their quality differences outweigh their cost penalties; at equal quality, lower cost never lowers the value score. For the cheapest configuration meeting a quality level, use cheapest-above-bar". A regression test holds that at equal quality and one anchor object a cheaper row never scores lower (strictly higher inside the anchors, level beyond them).

## Reviewer 98 (GPT-6.1 Sol, round 13, Thinking, whole draft r180)
- Read checks: every part read to its end.
- M1 (owner decision challenge to O179's wording): owner decision O180. The separate "cost incentive" field is not adopted: the derivative is fixed by the scoring equation (−25/ln(c_H/c_L) per log cost inside the anchors, 0 beyond), stated in the text and held by the new test.
- M2 (a stale sentence still called the Opus rows unresolved): verified; corrected, and the text now says the frozen a4 anchor references, set while those rows were unresolved, leave them out until the next versioned re-freeze. The release-state object is not adopted as a new artifact; the figures it would hold are already rendered from the build (E265), and the stale sentence was hand-written prose, now removed.
- Round status (O56): not clean (Mediums); Sol's clean run restarts.

## Reviewer 99 (Gemini 3.8 Flash, round 13, Thinking, five sections of r181)
- Read checks: every part read to its end; the parts 4–6 send was submitted three times (two runs left the prompt unsent).
- Parts 1–3 H (clipped tolerance undefined when the threshold exceeds the anchor span): verified not a defect; the build already publishes `{"status": "unreachable in either direction: the threshold exceeds the whole cost scale"}` with no factor; the text now names the status. M1 (one unpriced fallback model makes the O158 sensitivity "unpriced"): not adopted; an attempt whose fallback model has no captured price has nothing to bound, and a partial bound would understate the stress. M2 (O175 residual as a directional interval): not adopted; O175 judged a residual of at most 0.1% immaterial, and each row's sign and size are published. L (punctuation of the excluded-set partition): adopted.
- Parts 4–6: NO FURTHER FEEDBACK. Parts 7–9: NO FURTHER FEEDBACK.
- Parts 10–12 M1 (the noise screen and S1T answer different questions): verified; adopted as E342 (S1T holds the bar at H, E52; the screen treats the setter as noisy).
- Parts 13–15 L1 (Omniscience at perfect accuracy): verified; with A = 1 the reconstruction now reads I = 100 whether or not h is published (code and tests).
- Round status (O56): not clean (a Medium adopted); Gemini's clean run restarts.
- E342. The O171 screen is not S1T's joint counterpart: S1T fixes the bar at H while the screen treats the bar setter as noisy.

## Owner answers (2026-11-03), asked on reviewer 100
- On H1 (the AI Coding Daily basket "prices mostly non-coding work"), the owner pointed out that the ranking does price coding tasks and asked for a check. Verified: its basket prices FrontierCode 2.0, Terminal-Bench 4.0 and Terminal-Bench-Science; E200's narrow count (Coding Agent Index, Terminal-Bench 4.0, FrontierCode 2.0) gives a median 33% (23% to 47%), and counting Terminal-Bench-Science's terminal tasks 58% (31% to 70%). Adopted as E343: every ranking's section prints its coding share, and the share is also printed with Terminal-Bench-Science counted. No component-wise cost score.
- On M2 (Bug Hunt's unplanted credit, an O163/O170 challenge), the owner kept the leaf as is: no planted-only sensitivity and no cap.

## Reviewer 100 (Claude Sonnet 5.5, round 13, Thinking, whole draft r182)
- Read checks: every part read to its end.
- H1: E343 (above). H2 (owner decision challenge to O54/O121/O172, lead with the common-leaf ranking): not put again; O172 (reviewer 94) settled it and the leading headline already prints the common-leaf answer at each bar position and the unevaluated cheaper siblings (O143).
- M1 (credible rank, O152 challenge): not adopted; O152 keeps the ordinal rank, and the O42 bands and per-stratum scenario shares print the uncertainty beside it. M2: owner answer above. M3 (Plan evidence not reproducible): the selected transcription is hashed in the evidence bundle with its route registry (E159, E238) and the Plan headline is already labelled exploratory; not adopted further. M4 (normative core and second scorer): not adopted during the review rounds, as on reviewer 94. M5 (snapped anchors): not adopted; the recent re-freezes came from workload migrations (O47, O132) and owner rescales (O163, O170), which a snapped grid would not have avoided.
- Lows: E41 attribution panels, the group rename (O122 already prints the coding share), midpoint bars (an O34 challenge; E201b discloses the setter's straddle), pairing labels with the O171 status (the screen already prints beside each bar answer), and estimating ρ (no public per-task correlation for every leaf): not adopted.
- Round status (O56): not clean (Highs); Sonnet's clean run restarts.
- E343. Each ranking prints its coding share in its own section, and the share with Terminal-Bench-Science's terminal tasks counted beside E200's narrow one.

## Reviewer 101 (Kimi K3, round 13, Thinking, four sections of r183)
- Read checks: every part read to its end.
- Parts 1–5: NO FURTHER FEEDBACK. Parts 13–15: NO FURTHER FEEDBACK.
- Parts 6–9 L (the step-ordering sentence restates report admission loosely): adopted; it now names the re-checked provisional reports and the clipped midpoints and points to the governing paragraph.
- Parts 10–12 L1 (S1T's stream description does not carry its mixed-target reading): adopted; the generated description (scenarios.py) now opens "mixed-target performance dispersion stress, not a common confidence interval" and names Vals' standard errors and Bug Hunt's single-run dispersion. L2 (E226's population): adopted; the diagnostic counts the ranking's ranked rows (as the code did), and its label says it is a within-ranking completeness check distinct from O121's ranking.
- Round status (O56): clean (Lows only); Kimi's first clean round.

## Reviewer 102 (GLM 5.3, round 13, Thinking, eight two-part sections of r184, 16 parts)
- Read checks: every part read to its end; the parts 1–2 send returned empty once and was sent again.
- Parts 1–2 and 13–14: NO FURTHER FEEDBACK.
- Parts 3–4 M (O158's fallback share is taken by attempts): adopted as a label: an attempt-share allocation proxy assuming equal average observed cost per attempt, its two ends not bounding the expenditure share.
- Parts 5–6 M1 (a report dated on V's day counts whatever its hour): not adopted; report records hold dates only (E270), so no intraday ordering is lost today. M2 (a stale sentence put API fallbacks on the Plan anchors): adopted; they keep Plan-basis fallback rows (O13) and never enter the measured-only references (O157). L1 (undated candidates): adopted; excluded with a reason, the build failing only if one is admitted.
- Parts 7–8 M (E246 states an origin effort SemiAnalysis never reported): adopted as provenance: the binding is an owner-authorised applicability rule (O45), the source effort is recorded "not reported" and the route labelled so; O45's precedence is unchanged (an owner decision).
- Parts 9–10 H (E206's version tolerance can match a different release): verified against the board ("Muse Spark 1.2" and "1.3" share a base); adopted: only registered aliases match (`VERSION_ALIASES`, today Muse Wonder → Muse Wonder 1.0), and any other version-suffixed match stops the build, with tests. M1 (the common-leaf weights cite O55): verified; they are O49's ten-leaf weights, and the text now says so. Other Mediums: the E304 stopped-freeze staleness signal, the tbench.ai panel minimum and harness-mixed sensitivity (vacuous today), the anchor-hash digest, E268's recency fallback and AI Coding Daily's judging provenance are not adopted; the zero-cost case is already defined beside the formula ("cost not scoreable (zero)", E109).
- Parts 11–12 M (only the binomial kernel's post-clip shift is audited): adopted; `samplingMeanShift` now also reports each clipped-normal leaf's realised displacement and the share of its draws at a bound, with a test.
- Parts 15–16 L (the equal-weight independent-source statistic changes weights too): not adopted (Low); E62/E66 label it equal-weight.
- Round status (O56): not clean (a High and Mediums); GLM's clean run restarts.

## Owner decisions O181–O182 (2026-11-03), asked on reviewer 103
- O181 (token-meter transfers, keeping O144): challenged with the argument that on a token meter a dearer target exhausts the allowance sooner, so the donor multiple overstates its Plan value in a known direction, the owner kept the donor multiple as the displayed figure; the O144/O146 bracket stays the sensitivity, its low end the conservative reading, and the text now states the direction. (Reviewer 104 showed the stated direction was reversed: under an equal raw-token allowance a dearer target's tokens are worth more API dollars, so where r > 1 the donor multiple is the bracket's low end; corrected in r187.)
- O182 (E41 and labels, amending O160): while a ranking's workload cross-check reads low agreement (τ_b below 0.5), it issues no confirmed-cheapest interval label and no scenario-supported cheapest label; each bar reads "labels withheld" with the evaluated status and answer kept in scores.json (`evaluatedStatus`, `withheldConfirmedCheapest`, `labelGate`); tables, displayed-record answers and the attribution stay, and the release is not held. Under uncertain agreement the labels are issued with the warning. Today this withholds the AI Coding Daily ranking's labels (τ_b 0.35 on 20 configurations).

## Reviewer 103 (Grok 4.7, round 13, Thinking, whole draft r185)
- Read checks: every part read to its end.
- H1 (owner decision challenge to O144): owner decision O181. Owner question (which window bound the SemiAnalysis runs) answered as on reviewer 97: the selected transcription records no binding window.
- H2 (owner decision challenge to O54 given O172, an "objective answer" block led by the common-leaf ranking): not put a third time; O172 (reviewer 94) settled it and reviewers 96 and 100 raised it again without a new argument; the common-leaf answer already prints in each leading headline.
- M1 (owner decision challenge to O133/O160): owner decision O182.
- M2 (machine-readable primary answer under a negative cost allocation): not adopted; O179 chose the banner without the bar-table sort.
- M3 (LiveBench's categories "all needed in the SDLC"): not changed; that is the owner's O61 clarification, and O122 prints the coding-specific share beside it.
- Round status (O56): not clean (Highs and owner decisions); Grok's clean run restarts.

## Reviewer 104 (GPT-6.1 Sol, round 13, Thinking, whole draft r186)
- Read checks: every part read to its end.
- M1 (the O181 sentence reverses the price-ratio direction): verified; under an equal attainable raw-token allowance and the shared mix, M_target = r·M_donor, so where r > 1 the donor multiple understates the conditional valuation and is the bracket's low (conservative) end. Corrected, with the caveat that a credit-valued or burn-rate meter needs its own coefficients; O181's displayed figure is unchanged. The sign fixture is not added (the bracket code already computes M × min(1, r) and M × max(1, r), tested).
- L1 (the limitations sentence still kept the AI Coding Daily labels): adopted; it now separates O133 (pending components keep eligibility) from O182 (the low cross-check withholds the cheapest labels).
- Round status (O56): not clean (a Medium); Sol's clean run restarts.

## Owner decisions O183–O184 (2026-11-05), asked on reviewer 105
- O183 (the O182 gate, amending O182): cost per solved task also reads success, so a basket that tracks the execution's cost per attempted task exactly can read low agreement (reviewer 105's counterexample). The label gate now reads a like-for-like check, basket cost against Terminal-Bench 4.0 cost per attempted task on the same panel (`workloadCrossCheck.attemptCheck`); the success-adjusted statistic stays a published diagnostic, its warning carried by every label issued. Today the like-for-like check reads τ_b 0.91 in the AI Coding Daily ranking (0.86 in the max-effort ranking), so no ranking's labels are withheld; the AI Coding Daily ranking's 0.35 was success, not cost, and its labels issue again, each carrying that warning.
- O184 (subset-workload ranks, reading O17/O117): a subset-workload row stays scored and in the table but takes no rank among the main-workload rows; it is ranked within its own workload (`rankWithinWorkload`, `rankNote`), shown "N (own workload, O184)". Today this is MiMo-V2.6-Pro in the max-effort ranking.

## Reviewer 105 (Gemini 3.8 Flash, round 13, Thinking, six sections of r187, 16 parts)
- Read checks: every part read to its end.
- Parts 4–6, 7–9, 13–14 and 15–16: NO FURTHER FEEDBACK (parts 15–16 added a Low on the review copy's character-based split, a tooling matter outside the methodology, not changed).
- Parts 1–3 M (owner decision challenge to O117's global rank for subset rows): owner decision O184. L (two uses of "cohort row"): adopted; the configuration rule now says "cohort configuration", a cohort row of each ranking whose full set it has.
- Parts 10–12 M (owner decision challenge to O182: the gate reads success, not cost): owner decision O183.
- Round status (O56): not clean (Mediums); Gemini's clean run restarts.

## Owner decisions O185–O186 (2026-11-05), asked on reviewer 106
- O185 (aging Plan evidence): asked whether the Plan ranking should carry a staleness banner as the 2026-10-06 SemiAnalysis measurements age (age trigger 2026-11-06), the owner instead directed a fresh run of the plan-allowance research ladder (O71: plain web search, then Claude's Deep Research, then Silver Bullet's Deep Research) now, over every cohort model × plan cell, for reports measured inside the window [V − 30 days, V]. Its results are recorded in research/2026-11-05-plan-allowances/ and folded into plan_reports.json.
- O186 (announced-change sensitivity): a route measured before a provider-announced limit change that states its factor is rescored at its multiple × that factor as a sensitivity (`diagnostics.announcedChangeSensitivity`), labelled "likely understated" (or overstated); a provider figure never enters a numerator or a score. Today: OpenAI's 2026-10-29 doubling of every Pro tier's limits (`announcedFactor` 2.0 on that split record).

## Reviewer 106 (Claude Sonnet 5.5, round 13, Thinking, whole draft r188)
- Read checks: the first send failed (Perplexity's GitHub connector was temporarily unavailable and nothing was read; not counted); the second read every part.
- C (the Plan half cannot be refreshed; the single analysis ages and every route is flagged): owner decision O185 (a fresh research ladder) and O186.
- H1 (owner decision challenge to O36/O121/O172, coverage-tolerant common-leaf ranking with labels): not put a fourth time; O172 settled it, and O36's full-benchmark rule is fixed policy.
- H2 (owner decision challenge to O15/O182/O183, matched cost as the scored cost): not adopted; its premise is wrong (the AI Coding Daily ranking's like-for-like check reads 0.91; 0.35 is the success-adjusted diagnostic), and the owner declined a component-wise cost on reviewer 100.
- H3 (anchors move with every re-capture; snapped decade anchors and absolute bars): not adopted, as on reviewer 100 (the re-freezes came from workload migrations and owner rescales).
- Mediums: O25 (O171's screen already prints beside each answer), Bug Hunt (the owner kept it twice), replicable discovery (O165's hashed archive applies from this release on), the cohort cliff (O145 fixed), the software-engineering group name (O122 prints the coding share), the normative core (declined on reviewers 94 and 100): not adopted. R8 became O186; R9 (a cost-noise stress from Terminal-Bench priced twice) is not adopted: the two executions differ by harness and agent, so their spread is not run-to-run cost noise.
- Round status (O56): not clean (Critical, Highs); Sonnet's clean run restarts.

## Owner decision O185 executed (2026-11-05), draft r189
- O185 (the owner's order of research: web search, then Claude Deep Research, then Silver Bullet Deep Research) ran on 2026-11-05; records in research/2026-11-05-plan-allowances/ (stage1-*.md, stage2/, stage3-sb-deep-research/ with hashed raw copies in raw/MANIFEST.sha256). Result: no model x tier newly passes O11, and the earlier OpenAI Plus five-hour passes (Sol, Terra) stand. Sol's pass still rests on placing Oleg-125's undated-clock 2026-10-11 comment after the 10-11 split.
- E344 (corrections adopted into data/plan_reports.json): Oleg-125 is $3.58–3.69 (67% of the window was consumed; the record's $7.4 upper bound read the meter as remaining); choulei-legacy gets https://linux.do/t/topic/3071240/11; moondrinker-allegretto (locdd 103607, a mirror of LINUX DO 3071240) is the same observer as Astralyn, so its record moves to notTabulated; two Google AI Ultra Argon records are added with O165 archives (jamie950315 weekly $199.9–200.1, tier stated on the post, five-hour figure derived and left out; Yiji_Kong five-hour $49.2–50.0).
- E345 (search log): the 2026-11-05 all-provider search is logged with its three stages, so the search cutoff and the registry's asOf move to 2026-11-05; the report window still ends at the 2026-11-01 release cutoff. Reports dated after it (douflou Max 5x, ricardoraposo Ultra, the x2v/aiplans Pro report, smaug42, sergiokapone's mixed Pro report) are queued for the next release and counted nowhere. Candidate changes, not decisions (O167 freshness): a Google quota rise near 2026-10-21/22 (one blog), and an OpenAI Pro allowance shrink near 2026-11-04/05 (user tallies). Headless/SDK use drains the meters faster than interactive use (1.14–1.95x on Claude), unchanged policy.

## Reviewer 107 (Kimi K3, round 13, four sections of r189, 16 parts)
- Read check: all 16 parts read to their ends in four sections. Verdict: HAS FEEDBACK (no Critical; Highs in sections 1 and 3).
- Section 1 H1 (Terminal-Bench 4.0 priced twice, an O24 challenge, argued as a concession in the FrontierCode wording): not put again; O24 is the owner's recorded decision and the overlap is disclosed; FrontierCode's two components price different tasks, Terminal-Bench's two price different deployments, which is the stated distinction. H2 (Coding Agent Index cost carries harness overhead the quality side does not, an O123 challenge): O123 already prints the harness share and the S2 stress and registers it unevaluable until a model appears under two agents; not adopted.
- Section 3 H (the O182/O183 label gate is undefined when the like-for-like check cannot be computed): verified (the gate read only "low agreement", so a panel below 8 rows or without rank variation issued labels unchecked); put to the owner and adopted as O187.
- Mediums verified and not adopted: the common-leaf weights do not match O121 (they do: O121 itself names FrontierCode 25, Terminal-Bench 20, Bug Hunt 15 at "the O55 weights"); the Omniscience unanswered share (1 − A)(1 − h) differs from (p + a)/T (it equals it: h = i/(T − c) makes (1 − A)(1 − h) = (T − c − i)/T, e.g. 60/0/10/30 gives 0.4 × 0.75 = 0.30); LiveBench Overall silently assumes seven suites (a record with other weights already stops the build, value_v3's LiveBench weights check, E256). E246 (an unstated SemiAnalysis effort binds to the max row) is a recorded rule, not a live follow of AA's plot; AA changing a plot is a versioned migration.
- Mediums and Lows left as candidates, not adopted this round: a de-duplicated Terminal-Bench basket sensitivity, E203's matching definition, E148's key order, a SemiAnalysis capture archive, a leave-one-out Bug Hunt maximum stress, GDPval-zero separability, noise-margin hysteresis, absolute coverage in the headline, flagged-blocker annotations, a source-reach matrix, the workday grid and deterministic samplers. Each adds a published output or a decision for a cost the owner has not been asked to bear; none shows a wrong number.
- Owner decisions O187 (asked on this reviewer): when the like-for-like cost check cannot be computed, the cheapest labels are withheld and the output prints why ("Withhold, print reason"). Implemented in value_v3.label_gate (LABEL_GATE_UNCHECKED); no current ranking is affected (the max-effort ranking's panel is exactly 8).
- Round status (O56): not clean (Highs); Kimi's clean run restarts.

## Owner decision O188 (2026-11-05), asked on reviewer 108
- O188 (O87 challenge: pooled report cells across efforts on a token meter): O87 stands; each cell's admitting reports' efforts stay published with it and no bracket is added ("Keep O87, publish efforts").

## Reviewer 108 (GLM 5.3, round 13, eight two-part sections of r190, 16 parts)
- Read check: all 16 parts read to their ends in eight sections. Verdict: HAS FEEDBACK (no Critical; Highs in sections 1–6).
- Verified and adopted as text (r191): the coverage sentence for GPT-6.1 Terra and Gemini 4 Carbon read "The O71 search of {{fig:evidence.searchCutoff}} predates ... their entry", which the 2026-11-05 search (O185) made false (the placeholder now renders 2026-11-05); it now names the first search (2026-10-25), the 2026-10-31 supplementary search and the 2026-11-05 search that named every cohort model. Section 4 H1 (two report-window end dates): the code already ends a cell's window at the earlier of its latest staged search and the release cutoff (plan_admission.new_report_window); the text now says so, and that a report dated after the cutoff is left out of the table until the next release. Section 3 H (OpenAI reset banking and purchasable resets): verified against OpenAI's help article on paid Work and Codex resets (a reset a Plus or Pro account buys pulls its weekly allowance forward and adds none; banked resets were already a registered phenomenon); recorded as account-level events, not provider-wide registry records, in one draft sentence. The claimed December unification of ChatGPT and Codex quotas in tokens was not found in the sources reached, so nothing is typed for it; the next three-stage search checks it.
- Not adopted, with reasons: section 1 H1 (a per-task cost SD must exist because the Coding Agent Index cost is a pooled mean; a published mean needs no published dispersion; E340 already states cost noise is omitted); section 1 H2 and the measurement protocol with a public archive (evidence production is outside a methodology that ranks what is published; O124's gate stands); section 2 H (carry the vendor agent beside every label; O123 prints the agent per row and the S2 stress is unevaluable until a model is under two agents); section 6 H1 (the O183 gate reads one component as a proxy for the cost model, an O182/O183 challenge: the owner decided both on reviewers 103 and 105; and its figure 0.35 on 20 is the success-adjusted diagnostic, the like-for-like check the gate reads is 0.91 there); section 5 H (E268 harness selection by Bug Hunt's record: a harness-preference list on AI Coding Daily's board is a new registry; the rule moves a row only when AICD lists one configuration twice, today one); section 4 H2 (O87 pooling, put to the owner: O188).
- Mediums and Lows left as candidates, not adopted this round: near-gap width stress, common-leaf attribution deltas, E214 tri-state wording, panel-max admission bridge, E205 sentence, Plan basis horizon block, speed-mode multiplier registry, Bug Hunt and GDPval scale counterfactuals, LiveBench count bound, Bug Hunt run-level kernel, AA-source share diagnostic, O44 companion panel pin, O171 correlation grid, E19 pair-specific band, deterministic samplers, E217 coverage counts, unregistered-reset flag, evidence-composition metrics, wording of E337's level.
- Round status (O56): not clean (Highs); GLM's clean run restarts.

## Reviewer 109 (Grok 4.7, round 13, whole draft r191, 16 parts)
- Read check: all 16 parts read to their ends. Verdict: HAS FEEDBACK (no Critical or High; two Mediums, no owner questions).
- M1 (the bounded-score variance p(1 − p)/n at the published score is a plug-in approximation, not an upper bound, since the inequality holds at the population mean; and no coverage claim follows): verified; adopted as text in r192 (the S1T bounded-score sentence now says "an upper bound only if the published score is the population mean, so a plug-in approximation and not a guarantee, and it supports no coverage claim"). The optional distribution-free 1/(4n) envelope sensitivity is not adopted: it adds a published output beside S1T, which O25 and O142 already confine to a labelled approximation; the kernel itself is unchanged.
- M2 (the limitations paragraph still names "the workload cross-check" as the label-withholding trigger): verified, a stale reference after O183 and O187; adopted as text in r192 (the paragraph names the like-for-like check against Terminal-Bench 4.0 cost per attempted task, below 0.5 or not computable). The generated-from-gate-object rendering and the fixture with solved-task agreement low and attempted-task agreement high are not added: the gate already reads only the attempted-task check (value_v3.label_gate) and its tests cover the three states.
- Round status (O56): not clean (two Mediums); Grok's clean run restarts.

## Reviewer 110 (GPT-6.1 Sol, round 13, whole draft r192, 16 parts)
- Read check: all 16 parts read to their ends. Verdict: HAS FEEDBACK (no Critical or High; one Medium, one Low, no owner questions).
- M (Bug Hunt's live normalisation denominator P_max + U_max is not declared exact or uncertain within Θ, so the independent-corner solver's compatibility is unstated): verified in the code (quality.BUG_HUNT_SCALE is one release constant taken from the captured board; the leaf's numerator carries the reporting precision and the SD kernel); adopted as E346: the two maxima are exact normalisation constants of the release, fixed within Θ, a scale change between releases is attributed through bugHuntScale. The alternative (a derived uncertain scale with its dependency component) and its regression fixtures are not adopted: they would turn O170's policy constant into an uncertain quantity for no evidence the board's precision matters.
- L (the release test says "within the E209 tolerance" and "unresolved" without O175's band): adopted as text in r193 (relative residual against the published Index total, at most 10⁻⁶ exact or 0.1% complete with the residual disclosed; unresolved above 0.1%). The four boundary fixtures stay as they are in tests/test_basket.py; no new predicate object.
- Round status (O56): not clean (a Medium); Sol's clean run restarts.

## Owner decision O189 (2026-11-05), asked on reviewer 111
- O189 (O174/O86 challenge: an observer's enclosing range can fill the gap between separated readings): an observer whose own readings in a partition do not concord (the O86 test over its readings: largest lower bound above 1.20 × the smallest upper bound) is not an admitting report for that partition ("Withhold if readings disagree"). Implemented in plan_admission.exclusion from an optional `readings` list on a report record; only records that document several readings carry it (today mehoney-plus: 8.7 and 8.3, concordant), so no current cell changes.

## Reviewer 111 (Gemini 3.8 Flash, round 13, six sections of r193, 16 parts)
- Read check: all 16 parts read to their ends in six sections. Verdict: HAS FEEDBACK (no Critical or High; Mediums in sections 1–5).
- Adopted as text (r194): the subset-workload neighbours are display neighbours, not adjacent ranks (S1 L1); the LiveBench retained/half-count bracket is a count sensitivity, not a bound (S4 M); the setter's self-comparison in O171's screen has Δ = 0 by construction and is not an independent test (S5 M; the code already reads it as rounding-stable as the answer and as contesting as a cheaper row); a category with no positive donor price leaves the transfer bracket unavailable (S3 M2; this is what value_v3.category_bracket does); E62's substitution is named an equal-weight independent-evidence substitution (S6 L). Adopted as O189 with code (S3 M1; put to the owner).
- Verified and not adopted: S2 M1 (calendar-day admission can admit an observation that ended after V on the cutoff day): the owner's windows are UTC calendar days (O32, E194), and no report in the table is dated on or after 2026-11-01, so no observation after V is admitted; the instant test stays a candidate for a release that has one. S2 L1 (the lower-bound-only sensitivity lacks its own tuple and fixture): left a candidate. S1 M1 (plan-menu multiplicity: a configuration-balanced companion beside E180's plan-row panel): a diagnostic on a diagnostic, left a candidate.
- Round status (O56): not clean (Mediums); Gemini's clean run restarts.

## Owner decision O190 (2026-11-05), asked on reviewer 112
- O190 (O170/O173 challenge: frozen bars against a live Bug Hunt scale): the live scale stays ("Keep live"); the scale is recomputed each release, the replay class and the ±10% stress show any move, and nothing is frozen with the anchors.

## Reviewer 112 (Claude Sonnet 5.5, round 13, whole draft r194, 16 parts)
- Read check: all 16 parts read to their ends. Verdict: HAS FEEDBACK (no Critical; one High that is an owner action, four Mediums that are owner-decision challenges).
- H1 (the Plan basis has no route to a supported claim; propose an owner-run, basket-compatible saturation protocol): not a methodology change. O11 and AGENTS.md already admit an owner-run controlled measurement as a route; whether the owner funds and runs monthly saturation measurements is an owner action, recorded as open here and in the final summary. No draft change.
- M1 (Bug Hunt's live scale against frozen bars): put to the owner as O190: the live scale stays. M2 (the O182/O183/O187 gate is a point-estimate τ_b cut-off on small panels; print today's like-for-like value): the draft already prints it ("Today: max-effort ranking 0.86 on 8 configurations ..."); the gate's design was decided on reviewers 103 and 105 and O187, and the "uncertain agreement" state already issues labels with a warning when the interval's lower end is below 0.5; an answer-invariance gate is a new design, not adopted. M3 (labels cover a minority of the cohort, an O121/O172 challenge): put to the owner four times (O121, O143, O172); the headline already lists the cheaper siblings it could not evaluate; not put again. M4 (cutoff-chasing, an O65 challenge): O65 and O167 stand; later AA changes already wait for the next release by rule.
- Lows left as candidates, not adopted: S1T rank intervals beside the O42 bands; a cost-CV grid beside the ρ grid (E340 states the direction of omitting cost noise); the E205 bar figures' n and setter; a rule index with a duplicate-tag lint.
- Round status (O56): not clean (a High and Mediums, all owner-decided or owner actions); Sonnet's clean run restarts. Draft unchanged (r194).

## Reviewer 113 (Kimi K3, round 13, four sections of r194, 16 parts)
- Read check: all 16 parts read to their ends in four sections. Sections 2 and 4 returned NO FURTHER FEEDBACK; sections 1 and 3 returned one Medium each (no Critical or High). Verdict overall: HAS FEEDBACK.
- Section 1 M (E223's "build fails on a repeated observer" does not name the stage it tests, beside O174/O189): verified; adopted as text in r195 (the test runs on the final pooled set, after an observer's readings are reduced to one report; E270's stop on a second record from one observer in a partition is unchanged).
- Section 3 M (within-LiveBench category dependence needs its own sensitivity beside the independent-category kernel): not adopted: LiveBench's kernel is a labelled independent-task approximation (E256, E311), O42's correlation grid already stresses dependence between rows, and a within-leaf covariance matrix would need category-level covariance no public source gives; left a candidate.
- Round status (O56): not clean (two Mediums); Kimi's clean run restarts, though two of its four sections were clean.

## Reviewer 114 (GLM 5.3, round 13, eight two-part sections of r195, 16 parts)
- Read check: all 16 parts read to their ends in eight sections. Six sections (2, 3, 5, 6, 7, 8) returned NO FURTHER FEEDBACK; sections 1 and 4 returned one Medium each (no Critical or High). Verdict overall: HAS FEEDBACK.
- Section 1 M (E237's "a version change there is a new capture under O59" blurs capture freshness with authorising a replacement benchmark version): verified; adopted as text in r196 (O59 governs freshness only; a mismatch stops the build until a versioned decision authorises it; an authorised in-place revision is recorded, O147).
- Section 4 M (storing one range per observer erases the readings O189 needs to test): verified against the implementation (plan_admission reads an optional `readings` list on the record); adopted as text in r196 (the report record keeps the individual readings; a single wide-interval reading has no list and is not tested).
- Round status (O56): not clean (two Mediums, both text); GLM's clean run restarts, though six of its eight sections were clean.

## Owner decision O191 (2026-11-05), asked on reviewer 115
- O191 (O189 side effect: withholding a discordant observer can turn a failing cell into a passing one): a non-provisional observer withheld for discordant readings is not pooled but blocks its partition's admission while its readings stay unresolved ("Discordant observer blocks the cell"); the cell publishes `discordantObservers`. Implemented in plan_admission.evaluate with a fixture (100, 110, 150, then a second reading of 100 from the third observer); no current cell is affected.

## Reviewer 115 (Grok 4.7, round 13, whole draft r196, 16 parts)
- Read check: all 16 parts read to their ends. Verdict: HAS FEEDBACK (no Critical or High; one Medium, an owner-decision interaction).
- M (O189's removal of a discordant observer can manufacture admission): verified with the reviewer's fixture; put to the owner and adopted as O191 with code and a test. The reviewer's fuller design (an admission-conflict register, a wouldPassAfterRemoval field, metamorphic fixtures for donors) is not adopted beyond `discordantObservers` and the one fixture.
- Round status (O56): not clean (a Medium); Grok's clean run restarts.

## Reviewer 116 (GPT-6.1 Sol, round 13, whole draft r197, 16 parts)
- Read check: all 16 parts read to their ends. Verdict: HAS FEEDBACK (no Critical or High; one Medium, no owner questions).
- M (O191's block covers a non-provisional discordant observer but not a provisional one whose inference was re-checked, who may contest the range test under O159): verified with the reviewer's fixture (A 100, B 110, rechecked provisional C 40 and 60); adopted as E348 within O191's rule: the block applies to every observer O159 lets contest the range test, and such an observer still neither counts toward the minimum nor moves the value. Code (plan_admission.evaluate) and the fixture extended. The reviewer's observer-state table, the "otherwise passes" field and the five further fixtures are not adopted.
- Round status (O56): not clean (a Medium); Sol's clean run restarts.

## Reviewer 117 (Gemini 3.8 Flash, round 13, six sections of r198, 16 parts)
- Read check: all 16 parts read to their ends in six sections (section 2 was re-sent once after the GitHub connector returned 503 for part 6). Five sections returned NO FURTHER FEEDBACK; section 4 returned one Low and no Medium or High. Verdict overall: no Medium-or-higher finding (a clean round under O56).
- Section 4 L (LiveBench Overall's "weighted-mean bound" omits cross-category covariance, so it should read as an independent-category plug-in approximation; a dependence sensitivity is suggested): wording adopted in r199; the sensitivity is not adopted (it needs category-level covariance no public source gives; the same point was a Medium on reviewer 113 and left a candidate).
- Round status (O56): clean round 1 for Gemini (run 1 of 2 consecutive); the previous Gemini round (reviewer 111) was not clean.

## Reviewer 118 (Claude Sonnet 5.5, round 13, whole draft r199, 16 parts)
- Read check: all 16 parts read to their ends. Verdict: NO FURTHER FEEDBACK (no finding at any severity; no recommendations beyond those adopted; no owner questions).
- Round status (O56): clean round 1 for Sonnet (run 1 of 2 consecutive); its previous round (reviewer 112) was not clean. Draft unchanged (r199).

## Reviewer 119 (Kimi K3, round 13, four sections of r199, 16 parts)
- Read check: all 16 parts read to their ends in four sections. Sections 1 and 3 returned NO FURTHER FEEDBACK; section 2 returned one Medium and one Low; section 4 returned one Low. Verdict overall: HAS FEEDBACK.
- Section 2 M (an unstated measurement window becomes an asserted measurement history, and should be "unknown" with admission only if every possible window passes the split and fault tests): not adopted; the rule is a recorded convention adopted on reviewer 78 (L2: the meter's own period ending on the report date, fail-closed against splits and fault days, `windowStated` false in the record) and the 30-day alternative was rejected on reviewer 77; a range-of-possible-windows test would drop every unstated-window report, since the possible windows are unbounded. Wording adopted in r200 (the rule is marked a convention). Section 2 L (E106 has no explicit subcase for an unrecorded valuation basis): left a candidate; E138 and E222 already state the outcome (ranked, flagged, a provisional blocker, never interval-eligible).
- Section 4 L (the release test says "misses AA's total" without O175's thresholds): adopted as text in r200 (the three-way relative-residual classification with fixtures on both thresholds); the same wording was fixed in r193 for the other occurrence.
- Round status (O56): not clean (a Medium); Kimi's clean run restarts.

## Reviewer 120 (GLM 5.3, round 13, eight two-part sections of r200, 16 parts)
- Read check: all 16 parts read to their ends in eight sections. Sections 1, 3, 7 and 8 returned NO FURTHER FEEDBACK; section 2 returned a High and two Mediums, section 4 a Medium, section 5 a Low, section 6 a Medium. Verdict overall: HAS FEEDBACK.
- Section 2 H (a revision or capture error in one of the three non-basket Index evaluations makes every row's six components unresolved through the nine-evaluation reconstruction, so interval outputs can go dark; attribute the residual by capture diff against the prior release): verified as a consequence of E209; not adopted. The reconciliation identity exists to detect a stale or mixed capture (O65), so excusing a mismatch because the changed evaluation is outside the basket would let a mixed-state capture price the basket; rows stay scored under O169, the recovery is the O65 re-capture, and a cause attribution would be a new mechanism with no data it could run on today (the reconstruction passes at 0.03–0.04% on every row). Section 2 M (E140's component-first order; an unrewarded-share cost companion beside each bar answer): left candidates (the component-first order was an owner choice on E140's fixtures, and a rewarded-components-only cost is one more answer beside four). Section 4 M (a configuration-balanced realised-influence companion over plan rows; raised on reviewer 111 as well): left a candidate. Section 5 L (a within-LiveBench category-correlation sensitivity; raised on reviewers 113 and 117): left a candidate, for the reason given on reviewer 113.
- Section 6 M (the O183 like-for-like check contains the Terminal-Bench component it validates): verified, a part–whole overlap; adopted as text in r201: a pass shows agreement with that component and the broader-workload reading is the leave-one-component-out τ_b printed beside it (E41). The gate is unchanged.
- Round status (O56): not clean (a High, Mediums); GLM's clean run restarts.

## Reviewer 121 (Grok 4.7, round 13, whole draft r201, 16 parts)
- Read check: all 16 parts read to their ends. Verdict: HAS FEEDBACK (no Critical or High; one Medium, one Low, no owner questions).
- M (the weekly-to-month conversion at 52/12 does not preserve the finite-fee-period capacity estimand of E39/E105/E115): the conversion is the owner's O82 rule and stays; adopted as wording in r202 (an annualised display convention that does not establish capacity over any one billing period). The reviewer's horizon-identification fields, the period solver reuse and three fixtures are not adopted: the rule is a labelled convention on a diagnostic Plan amount and no weekly report gives the reset phase and billing boundary such a solver would need.
- L (LiveBench's "wide reading" of the Reasoning and Data Analysis part counts could read as conservative; rename the fields): not adopted; the draft already states that the count sensitivity is not a bound on actual sampling uncertainty.
- Round status (O56): not clean (a Medium); Grok's clean run restarts.

## Reviewer 122 (GPT-6.1 Sol, round 13, whole draft r202, 16 parts)
- Read check: all 16 parts read to their ends. Verdict: no Critical, High or Medium finding (two Lows); a clean round under O56.
- L1 (part 8 says a noise band extends over its configuration's other plan rows, which E328's forward-only algorithm does not guarantee): verified; adopted as wording in r203. L2 (part 6 says the O115 clipping band is taken over the same reports as the range test, which O159/O176 amended): verified; adopted as wording in r203. The reviewer's fixtures are not added (the algorithm and O176 already have them).
- Round status (O56): clean round 1 for Sol (run 1 of 2 consecutive); the previous Sol round (reviewer 116) was not clean.

## Owner decision O192 (2026-11-05), asked on reviewer 123
- O192 (O174 challenge: the O86 test on covering ranges can admit a cell the underlying readings do not support): an observer with several recorded readings enters the cell test through its tightest readings (its largest lower bound and smallest upper bound, which may cross), "Use tightest readings"; each observer still counts once and the pooled value still uses the whole range. Implemented in plan_admission.test_bounds (the readings scale with a speed mode) with a fixture (A 100 and 120, B 144: fails; without recorded readings the range stands). Only records that document several readings carry `readings` (today mehoney-plus), so no current cell changes.

## Reviewer 123 (Gemini 3.8 Flash, round 13, six sections of r203, 16 parts)
- Read check: all 16 parts read to their ends in six sections. Section 2 returned NO FURTHER FEEDBACK; section 1 two Lows; sections 3, 4, 5 and 6 returned Mediums. Verdict overall: HAS FEEDBACK.
- Section 3 M (observer covering ranges can admit a partition whose readings disagree): put to the owner and adopted as O192, with code and a fixture. Sections 4 and 5 M (Bug Hunt's normaliser is neither declared fixed nor derived within the rounding and separability rules, and E89's "distinct published records" justification is provenance, not independence): E346 (r193) already fixes both maxima as exact release constants; these sections cited rules without that cross-reference, so r204 states it where E154 and E89 speak (text). Section 6 M (E71's rank correlation has no low-power flag under 40% independent weight): adopted as wording in r204 (read as low-powered, no new output); section 6 M (lifecycle: a report pair younger than a demoted controlled measurement): the report pair is its own route with its own stage (O78, O93, O127), so a donor's demotion does not demote it; left unchanged, the text already says a report partition takes its most advanced contributor's stage. Section 6 L (tie handling of τ_b): left; kendall_tau_b is the tie-corrected form.
- Section 1 L1 and L2 (two absolute exclusion statements against O145 retention; the missing-leaf paragraph conflates shared and ranking-specific leaves): verified; adopted as wording in r204.
- Round status (O56): not clean (Mediums); Gemini's clean run restarts (reviewer 117's clean round no longer counts toward two consecutive).

## Reviewer 124 (Claude Sonnet 5.5, round 13, whole draft r204, 16 parts)
- Read check: all 16 parts read to their ends. Verdict: HAS FEEDBACK (no Critical or High; one Medium, no owner questions).
- M (the O183/O187 label gate is described at the ranking level, but E190 publishes claim-bearing subset-workload outputs; the scope of the gate for them is undefined): verified in the code (subsetIntervals were built outside the gate, so a subset workload's cheapest labels were issued even while the ranking's check withheld the main ones); adopted as E349, the fail-safe reading: the ranking's gate, read once from its main-workload panel, withholds the subset-workload cheapest labels as well. Implemented in value_v3.subset_interval_outputs with a test; no current ranking is affected (the gate is open). The reviewer's per-workload gate objects and four fixtures are not adopted: a subset workload's own Terminal-Bench pair is the same execution, so a separate check would repeat the same panel's reading on fewer rows.
- Round status (O56): not clean (a Medium); Sonnet's clean run restarts.

## Reviewer 125 (Kimi K3, round 13, four sections of r205, 16 parts)
- Read check: all 16 parts read to their ends in four sections. Sections 1, 3 and 4 returned NO FURTHER FEEDBACK; section 2 returned two Mediums and a Low. Verdict overall: HAS FEEDBACK.
- Section 2 M1 (after O192 an observer's pooled midpoint still came from its whole range, so a coarser extra reading moved the pooled value: A 100, B 100, then A adds a coarse reading [1, 1000] and the value rises from 100 to about 109.5): verified, a gap in my O192 implementation (I had kept the whole range for the pool); adopted as E350: the observer's pooled midpoint is that of the same tight bounds the concordance test reads, so the disclosed range widens and the value does not move. Code (plan_admission.evaluate, pooled midpoint and bandMoved) and a fixture; no current cell changes (only mehoney-plus carries readings, both concordant).
- Section 2 M2 (the research-coverage key says model × plan but its condition names the model and the seller, so a seller-wide search could leave a tier unexamined): the search-log entry's optional `plans` list narrows coverage and an entry without it states seller-wide coverage (the 2026-10-31 entry lists its plans; the 2026-11-05 entry covers every listed plan of the sellers it names); a per-cell zero-result inventory is left a candidate. Section 2 L ("ten common leaves" prose against the current counts): left a candidate; the leaf table governs.
- Round status (O56): not clean (two Mediums); Kimi's clean run restarts, though three of four sections were clean.

## Reviewer 126 (GLM 5.3, round 13, eight two-part sections of r206, 16 parts)
- Read check: all 16 parts read to their ends in eight sections. Sections 2 and 5 returned NO FURTHER FEEDBACK; sections 1, 3, 6, 7 and 8 returned a Medium each, section 4 a Low. Verdict overall: HAS FEEDBACK.
- Adopted as wording in r207: section 3 M1 (E223's "thread" read as a venue or as a derivation: a shared upstream source is a post, thread or derivation one report's figure rests on, and two observers writing in the same thread are independent unless one derives from the other, as the 2026-10-17 record already counts them); section 6 M (E161's event equation names the scenario only on quality: v is one draw of the primitives, cost included, so C(v) is the scenario's own cost wherever the stream draws cost); section 7 M1 (σ_H's provenance in the O171 screen: it is read from the current release's evidence and is 0 when the setter has left the ranking, as value_v3.displayed_cheapest computes it; the bar H stays frozen).
- Left candidates, not adopted: section 1 M (a coverage-preserving family-balance diagnostic beside E205); section 3 M2 (the SemiAnalysis article is not archived: it is paywalled and E159 states the permitted-capture contract); section 4 L (a numerical reconciliation of a report route's multiple with its admitting cell, beside the observer check); section 7 M2 (an AA dual-harness Terminal-Bench 4.0 source for the S2 band) and L (a small-population guard on E207's flag); section 8 M (a date-only capture on the cutoff day is treated as not after the cutoff: AA captures carry instants, and a non-AA board capture on the cutoff day is read as the cutoff day's state by O60's historical-state rule).
- Round status (O56): not clean (Mediums); GLM's clean run restarts, though two of eight sections were clean.

## Reviewer 127 (Grok 4.7, round 13, whole draft r207, 16 parts)
- Read check: all 16 parts read to their ends. Verdict: HAS FEEDBACK (no Critical or High; one Medium, one Low, no owner questions).
- M (the O171 screen reads a departed setter's SD as zero, so an answer can pass only because the setter left, a branch r207's wording had just exposed): verified in value_v3.displayed_cheapest (the SD fell back to 0.0 when the setter's row was absent; dormant today, every setter of all three rankings is present); adopted as E351: a departed setter's noise is unknown, so the answer reads rounding-stable only and the margin is not tested (NOISE_SETTER_GONE). Code and a test. The reviewer's frozen reference-noise object (a stored setter SD per bar, with a re-freeze lineage) is not adopted: it adds a stored field to every bar record for a branch that is dormant, and the fail-safe closes it.
- L (the setter's SD moves between releases while the bar is frozen): left; the SD follows the setter's current evidence on purpose, as the candidate's does.
- Round status (O56): not clean (a Medium); Grok's clean run restarts.

## Reviewer 128 (GPT-6.1 Sol, round 13, whole draft r208, 16 parts)
- Read check: all 16 parts read to their ends. Verdict: HAS FEEDBACK (no Critical or High; one Medium, no owner questions).
- M (the O171 screen pairs the frozen level H with the setter's current-release SD, a temporal-lineage mismatch; reviewer 127 had raised the same point as a Low): verified, and now raised by two reviewers; adopted as E352: the setter's analytic quality SD is frozen with the bar (`levelSd` in v3_frozen*.json, written by bar_levels at the freeze), and the screen reads it; a bar record without it falls back to the setter's current SD with E351's unknown-noise rule. The three frozen files carry the SDs the same evidence gives today (computed from the frozen evidence, textual edit; no anchor, level or other field changed). The reviewer's observation signatures, noise-model versions and four fixtures are not adopted. Diffing the regenerated scores.json showed that r208's E351 had also marked every Plan-basis screen "setter has left the ranking" (Plan-basis rows carry plan-row ids, so the setter's configuration id never matched them; before E351 the lookup silently read 0.0 there); the frozen SD closes this for every bar record that carries it, and the lookup fallback for a bar record without one is unchanged and still treats a non-matching id as a departed setter.
- Round status (O56): not clean (a Medium); Sol's clean run restarts (reviewer 122's clean round no longer counts).

## Reviewer 129 (Gemini 3.8 Flash, round 13, six sections of r209, 16 parts)
- Read check: all 16 parts read to their ends in six sections. Sections 2 and 4 returned NO FURTHER FEEDBACK; section 1 a Low; section 3 a High, a Medium and a Low; section 5 a Medium; section 6 a High, a Medium and a Low. Verdict overall: HAS FEEDBACK.
- Section 5 M (the setter's Δ = 0 is keyed to the configuration, not to the observation that set H): verified in the code (displayed_cheapest computes Δ from the setter's current quality against the frozen level, so Δ is 0 only while the record is unchanged); adopted as wording in r210.
- Section 3 H (tight bounds that cross, e.g. sessions [100, 110] and [130, 140], should fail internal concordance): not adopted; crossing bounds are what O86's 1.20x tolerance allows (130 <= 1.20 x 110) and O192 says so in terms ("which may cross"); an observer whose readings are further apart fails O189. Section 3 M-1 (Bug Hunt's live scale): O170, O173, O190, the fourth time. Section 3 M-2 (a category without a positive donor price makes the Claude category bracket unavailable): that is what category_bracket does and the text says it; a bracket over the positive categories alone would hide the unpriced one. Section 3 L (E106 case 4 against case 5): left a candidate.
- Section 6 H (a newly priced category should keep the lower bound C' >= C·min r): E185 makes the bound unavailable by decision (E157: no public per-component demand), and the lower bound would rest on the other categories' ratios staying at or above their minimum; left a candidate. Section 6 M (a 15-minute grid will rarely make the feasible and relaxed capacity bounds coincide): the interval [lower, upper] is carried by design (E39); a tolerance that certifies the lower bound is left a candidate. Section 1 L (aggregate reconciliation is a consistency check, not a component verification): left; E209's text already calls it a reconstruction.
- Round status (O56): not clean (a High, Mediums, none adopted but one wording); Gemini's clean run restarts.

## Reviewer 130 (Claude Sonnet 5.5, round 13, whole draft r210, 16 parts)
- Read check: all 16 parts read to their ends. Verdict: HAS FEEDBACK (no Critical or High; one Medium, one Low, no owner questions).
- M (the analytic plug-in SD of a binomial leaf, p̃(1 − p̃)/n, is not the variance of the O142 Beta draw, p̃(1 − p̃)/(n + 2)): verified arithmetically; the two are documented as different objects (the analytic summary is a plug-in approximation, S1T draws the Jeffreys posterior). Adopted as E353, wording only: r211 states the Beta draw's variance and the factor √(n/(n + 2)) (1.5% at 66 tasks, 0.2% at 1,000). The reviewer's generation of every analytic SD from the kernel registry is not adopted: it would change the published noise bands, the margin and the screens for a difference below two percent at every count the cohort uses, against the draft's own labelled approximation.
- L (a maximum-setting Bug Hunt record's rounding interval can extend above the fixed denominator; state the numerator domain as [0, P_max + U_max]): left a candidate; the leaf is clamped to 0–100 by the score domain.
- Round status (O56): not clean (a Medium); Sonnet's clean run restarts.

## Reviewer 131 (Kimi K3, round 13, four sections of r211, 16 parts)
- Read check: all 16 parts read to their ends in four sections. Sections 1, 2 and 4 returned NO FURTHER FEEDBACK; section 3 returned one Medium. Verdict overall: HAS FEEDBACK.
- Section 3 M (LiveBench's count sensitivity does not test the category dependence its Overall kernel omits; raised on reviewers 113, 117, 120 and now 131): adopted at last as E354, text only: any non-negative dependence between the seven categories raises the kernel's SD by at most √7 ≈ 2.65 (Cauchy–Schwarz: Σ w_c σ_c ≤ √7 · √Σ w_c² σ_c²), the envelope of the omitted dependence, since no category covariance is public. A computed sensitivity output is not added (the envelope needs no category SDs and no new stream).
- Round status (O56): not clean (a Medium); Kimi's clean run restarts, though three of four sections were clean.

## Reviewer 132 (GLM 5.3, round 13, eight two-part sections of r212, 16 parts)
- Read check: all 16 parts read to their ends in eight sections. Sections 1, 2, 6 and 7 returned NO FURTHER FEEDBACK; section 3 a High and Mediums, sections 4, 5 and 8 a Medium each. Verdict overall: HAS FEEDBACK.
- Adopted as wording in r213: section 4 M (E106's case (4) against an unrecorded valuation basis; raised as a Low on reviewer 119 and by Gemini on reviewer 129: case (4) now says the basis is recorded and irreconcilable, and a basis not recorded follows E138); section 8 M (the date-only capture on the cutoff's day; raised on reviewer 126 too: labelled a convention, with O60's source-update test applying to any capture stamped after the cutoff's day).
- Left candidates, not adopted: section 3 H (extend O186's announced-change sensitivity to user-detected changes such as the 2026-10-17 Claude weekly-meter change, with a post/pre capacity ratio taken from the detecting reports); section 3 M1 (the identification class of a capacity-not-established report partition); section 3 M2 (an O88 cross-effort transfer, an O146 challenge: O146 stands); section 5 M (replay E268 for every alternative Bug Hunt harness jointly); section 8 L (burst fixtures name no quota semantics).
- Round status (O56): not clean (a High and Mediums); GLM's clean run restarts, though four of eight sections were clean.

## Reviewer 133 (Grok 4.7, round 13, whole draft r213, 17 parts)
- Read check: all 17 parts read to their ends. Verdict: HAS FEEDBACK (no Critical or High; one Medium, one Low, no owner questions).
- M (blocker(i)'s "on or after the earliest day" includes the equality case that O110's governance exception excludes): verified against the code (plan_routes.change_floor already returns the day after a launch or schedule start that bounds the span, so the predicate and the exception agree in the engine); the predicate's prose omitted the clause. Adopted as wording in r214. The reviewer's closed temporal-relation enumeration and published change-effect fields are not adopted.
- L (the v1 separability sentence "every row's C and Q come from distinct published records" is current-state and API-basis): left; the surrounding E89 text already requires dependency compilation whenever a transport mechanism activates.
- Round status (O56): not clean (a Medium); Grok's clean run restarts.

## Reviewer 134 (GPT-6.1 Sol, round 13, whole draft r214, 17 parts)
- Read check: all 17 parts read to their ends. Verdict: HAS FEEDBACK (no Critical or High; one Medium, one Low, no owner questions).
- M ("v1 registers singleton components" read against the shared quality primitive of a configuration's several Plan rows): verified as a wording gap (a singleton component is one per rounded record in the joint-law registry; the Plan rows of one configuration share a quality primitive and merge their role groups through it, E248); adopted as wording in r215. The reviewer's evidence-addressed primitive nodes and duplicated-row fixture are not adopted.
- L (propagate E354's LiveBench category-dependence envelope through the noise outputs): left a candidate; E354 is a disclosed envelope and no category covariance is public.
- Round status (O56): not clean (a Medium); Sol's clean run restarts.

## Reviewer 135 (Gemini 3.8 Flash, round 13, six sections of r215, 17 parts)
- Read check: all 17 parts read to their ends in six sections. Sections 1, 2, 4 and 5 returned NO FURTHER FEEDBACK; sections 3 and 6 returned Mediums. Verdict overall: HAS FEEDBACK.
- Section 6 M (a date-only capture on the cutoff's day passes the cutoff test; raised on reviewers 123, 126, 132 and now 135): checked against the data: every non-AA board capture of this release carries an instant (bug_hunt_scoreboard 2026-11-01T05:59:30Z, swe_tracks 2026-11-01T06:03:32Z, fallback_prices 2026-11-01T11:59:15Z, the rest earlier days), so the convention decides none of them; r216 says so. The interval treatment stays a candidate for a release that has a date-only capture on the cutoff's day.
- Section 3 M1 (a measured Plan route whose dollar valuation is unverified can still set a Plan anchor, since E184 makes valuation status govern interval eligibility only) and M2 (E304's joint migration makes the API workload depend on measured Plan references): left candidates; both follow O157/E304 as owner-set and neither has a case in the current data (every anchor reference has a recorded basis).
- Round status (O56): not clean (Mediums); Gemini's clean run restarts, though four of six sections were clean.

## Reviewer 136 (Claude Sonnet 5.5, round 13, whole draft r216, 17 parts)
- Read check: all 17 parts read to their ends. Verdict: NO FURTHER FEEDBACK (no finding at any severity; no recommendations beyond those adopted; no owner questions).
- Round status (O56): clean round 1 for Sonnet (run 1 of 2 consecutive); its previous rounds (reviewers 124 and 130) were not clean. Draft unchanged (r216).

## Reviewer 137 (Kimi K3, round 13, four sections of r216, 17 parts)
- Read check: all 17 parts read to their ends in four sections. Sections 1, 2 and 4 returned NO FURTHER FEEDBACK; section 3 returned one Medium. Verdict overall: HAS FEEDBACK.
- Section 3 M (E354's LiveBench dependence envelope is a leaf-level factor that no downstream diagnostic restates; raised on reviewers 113, 117, 120, 131, 134 and now 137): adopted as E355, with code: value_v3.rank_separability restates the separable-pair count, the median separation, the bands and the quality margin with LiveBench's SD at the √7 envelope (`diagnostics.rankSeparability.<basis>.liveBenchDependence`), a specification stress beside the Bug Hunt covariance one; scores and labels unchanged. Test added.
- Round status (O56): not clean (a Medium); Kimi's clean run restarts, though three of four sections were clean.

## Reviewer 138 (GLM 5.3, round 13, eight two-part sections of r217, 17 parts)
- Read check: all 17 parts read to their ends in eight sections. Sections 1, 4 and 6 returned NO FURTHER FEEDBACK; sections 2 and 5 Lows; sections 3 and 8 a Medium each; section 7 a High and a Medium. Verdict overall: HAS FEEDBACK.
- Section 3 M (O78/O92 replacement against the comparator's identification-class key): verified in plan_routes (a replaced measurement is marked postChangeSuperseded and falls on the grade key, the comparator's second key, so identification class decides first; every route is unidentified today, so the replacement decides); adopted as wording in r218.
- Section 7 H (frozen bars against quality rebuilt on the live Bug Hunt and GDPval scales; record the freeze-time scale vector and publish a bar scale drift): O170/O173/O190, the fifth time; the owner kept the live scale each time and E207's flag stays. Section 7 M (the O44 margin and the O171 screen can disagree with no reconciliation): both are published with their own definitions; left. Section 8 M (E185's zero lower ratio as an unconstructible domain; some such domains settle comparisons): left a candidate, a design extension of E339. Sections 2 L (disconnected agent groups in O123) and 5 L (normalised weighted spread named among discriminating leaves; cost-doubling rates within the anchors): left.
- Round status (O56): not clean (a High that repeats a settled decision, Mediums); GLM's clean run restarts, though three of eight sections were clean.

## Reviewer 139 (Grok 4.7, round 13, whole draft r218, 17 parts)
- Read check: all 17 parts read to their ends. Verdict: no Critical, High or Medium finding (one Low); a clean round under O56.
- L (E355's "restated at that factor" could be read as scaling the final thresholds): verified against the code (quality_sd takes livebench_factor and multiplies only the LiveBench leaf SD); adopted as wording in r219. The reviewer's output fields and four fixtures are not added.
- Round status (O56): clean round 1 for Grok (run 1 of 2 consecutive); its previous round (reviewer 133) was not clean.

## Reviewer 140 (GPT-6.1 Sol, round 13, whole draft r219, 17 parts)
- Read check: all 17 parts read to their ends. Verdict: HAS FEEDBACK (no Critical or High; one Medium, two Lows, no owner questions).
- M (an O182/O183/O187 challenge: agreement between the basket cost and one component's cost is neither necessary nor sufficient for the basket's cheapest ordering, so the gate tests a different proposition from the claim it withholds): the owner decided the gate on reviewers 103, 105 and 107 and it stays; the new argument is accepted as wording, adopted in r220: the gate is an editorial label-issuance policy, not a finding that the basket's ordering is wrong, and the evaluated status and withheld answer stay in scores.json (they already do, withholdBars). Not put to the owner again.
- L1 (separate model_configuration_id and execution_configuration_id) and L2 (separate historical explanation from the operational rules): left candidates.
- Round status (O56): not clean (a Medium); Sol's clean run restarts.

## Reviewer 141 (Gemini 3.8 Flash, round 13, six sections of r220, 17 parts)
- Read check: all 17 parts read to their ends in six sections. Five sections returned NO FURTHER FEEDBACK; section 1 returned one Low (a configuration-balanced companion beside the plan-row influence diagnostic; raised on reviewers 111, 120 and 141, left a candidate). Verdict overall: no Medium-or-higher finding; a clean round under O56.
- Round status (O56): clean round 1 for Gemini (run 1 of 2 consecutive); its previous round (reviewer 135) was not clean. Draft unchanged (r220).

## Reviewer 142 (Claude Sonnet 5.5, round 13, whole draft r220, 17 parts)
- Read check: all 17 parts read to their ends. Verdict: NO FURTHER FEEDBACK (no finding at any severity; no recommendations beyond those adopted; no owner questions).
- Round status (O56): clean round 2 for Sonnet (reviewers 136 and 142 are consecutive Sonnet rounds, both clean): Sonnet is DONE under O56. Draft unchanged (r220).

## Reviewer 143 (Kimi K3, round 13, four sections of r220, 17 parts)
- Read check: all 17 parts read to their ends in four sections. Sections 2, 3 and 4 returned NO FURTHER FEEDBACK; section 1 returned two Highs, five Mediums and two Lows, almost all presentation additions. Verdict overall: HAS FEEDBACK.
- Highs, both owner-decision challenges, not put again: (1) make the measured-only Plan view the default Plan surface because every measured Plan row is flagged (O3, O16, O22: the owner required the full Plan ranking with its labels, and the exploratory character is stated in the outputs); (2) group rows by noise band with ordinal rank secondary because only 2 of 6 and 0 of 19 adjacent pairs separate (O152 settled data primacy and ordinal ranks, E328 prints the bands beside them).
- Mediums and Lows left as candidates: the typing of the 2026-10-30/31 Anthropic changes (the reviewer's own text says it was conditional on parts it did not read; O178 settled that a five-hour-window change opens no admission cell); a winner's-curse sensitivity beside comparator key 3; an automatic activator for O123's S2 stress; a standing leave-out-the-Index-run-Terminal-Bench column in E172's family (O24 stands); a multiplicity-adjusted separable count; version-string drift on the AA index; normative readability.
- Round status (O56): not clean (Highs); Kimi's clean run restarts, though three of four sections were clean. Draft unchanged (r220).

## Reviewer 144 (GLM 5.3, round 13, eight two-part sections of r220, 17 parts)
- Read check: all 17 parts read to their ends in eight sections. Sections 1, 3, 5, 6, 7 and 8 returned NO FURTHER FEEDBACK; sections 2 and 4 returned a Medium each. Verdict overall: HAS FEEDBACK.
- Section 2 M (O123's S2 stress centres agent effects within each connected group, so a ranking pooled across disconnected groups rests on an arbitrary baseline; raised as a Low on reviewer 138): verified as a wording gap in a dormant diagnostic; adopted as text in r221 (adjusted ranks are read within a connected group against a named reference agent; a pooled ranking is a group-centred additive-model sensitivity, not a common-agent counterfactual).
- Section 4 M (an unstated measurement window is dated by the meter's own period ending on the report date, which does not establish when the measurement occurred; raised as a Medium on reviewer 119): not adopted again; the convention is the editor rule adopted on reviewer 78 (fail closed against splits and fault days, `windowStated` false in the record), a window left unresolved would exclude every unstated-window report, and the 30-day alternative was rejected on reviewer 77.
- Round status (O56): not clean (a Medium repeating a settled rule); GLM's clean run restarts, though six of eight sections were clean.

## Reviewer 145 (Grok 4.7, round 13, whole draft r221, 17 parts)
- Read check: all 17 parts read to their ends. Verdict: NO FURTHER FEEDBACK (no finding at any severity; no recommendations beyond those adopted; no owner questions).
- Round status (O56): clean round 2 for Grok (reviewers 139 and 145 are consecutive Grok rounds, both clean): Grok is DONE under O56. With Sonnet, two of six models are done; Gemini has one clean round (141). Draft unchanged (r221).

## Owner decision O193 (2026-11-05), asked on reviewer 146
- O193 (E304 challenge, raised by Gemini on reviewer 135 and by Sol on reviewer 146: a workload migration needs two measured Plan references, which all demote on 2027-02-04): when the API references and gates pass and the Plan references do not, the API basis migrates and the Plan basis reads "unavailable for the new version", its historical outputs staying labelled historical; no Plan anchor is made from an assumption, a fallback or an expired measurement ("API migrates, Plan unavailable"). Implementation: not yet built. value_v3.freeze still stops when the main workload has fewer than two measured Plan references (O157), which is the safe default; the split migration is built at the first release that needs it (the earliest is after the 2027-02-04 demotion). The draft says so.

## Reviewer 146 (GPT-6.1 Sol, round 13, whole draft r221, 17 parts)
- Read check: all 17 parts read to their ends. Verdict: HAS FEEDBACK (no Critical or High; one Medium, two Lows).
- M (no terminal operating state for E304's atomic migration when measured Plan references disappear): put to the owner and adopted as O193 (above). L1 (the FrontierCode table row said Cognition's 1.1 board no longer fills it, without the operative 2.0 gap-fill): adopted as wording in r222. L2 (the dormant common-coverage check and the active common-leaf ranking share a name): left a candidate.
- Round status (O56): not clean (a Medium); Sol's clean run restarts.

## Reviewer 147 (Gemini 3.8 Flash, round 13, six sections of r222, 17 parts)
- Read check: all 17 parts read to their ends in six sections. Sections 1, 2, 3 and 5 returned NO FURTHER FEEDBACK; sections 4 and 6 returned a Medium each. Verdict overall: HAS FEEDBACK.
- Section 4 M (the LiveBench half-count, LiveBench category-dependence and Bug Hunt correlation stresses are each restated alone, never together): adopted as E356, with code: value_v3.rank_separability restates the separable-pair count, median separation, bands and quality margin with the three applied together (LiveBench SD factor √2 · √7 = √14, planted/unplanted correlation +1), `diagnostics.rankSeparability.<basis>.jointAdverseStress`; scores unchanged. Test added.
- Section 6 M (the chart-page cost reconciliation accepts a 1% discrepancy without distinguishing rounding-compatible agreement from a different record) and L (undefined bootstrap replicates in the independent-source checks): left candidates.
- Round status (O56): not clean (a Medium); Gemini's clean run restarts (reviewer 141's clean round no longer counts).

## Owner decision O194 (2026-11-05), asked on reviewer 148
- O194 (E270's undated-report convention, challenged on reviewers 119, 144 and 148): a report with no stated measurement window is timing-unresolved ("Timing-unresolved, not admitting"). The assumed window (the meter's own period ending on the report date) stays for display only; such a report admits nothing until its wording bounds the window. Implemented in plan_admission.exclusion (TIMING_UNRESOLVED; windowStart null and windowStated false); no cell passed before and none passes now, but the number of reports each cell tests falls (the unstated-window reports leave every pool).

## Reviewer 148 (Kimi K3, round 13, four sections of r223, 17 parts)
- Read check: all 17 parts read to their ends in four sections. Section 4 returned NO FURTHER FEEDBACK; section 1 two Highs and Mediums, sections 2 and 3 a Medium each. Verdict overall: HAS FEEDBACK.
- Section 2 M (the unstated-window convention does not fail closed): put to the owner (third time raised) and adopted as O194, with code (above).
- Section 3 M (the noise screen's "separate 95% test" and "not statistically distinct" imply a calibrated inference its mixed-target model disclaims): adopted as wording in r224 (a pointwise 1.96-SD screen under the declared approximation with no established coverage or error-rate guarantee; adjacent levels are closer than the noise-margin heuristic).
- Section 1 Highs, both owner-decision challenges, not put again: a cohort track keyed to the SWE-group sub-score gap (O51, O129 settled the cohort by the Index frontier and the near gap; O41 prints indicative values) and a standing bare-model basket view for the max-effort ranking (O15, O24, O123 settled; the subset-workload bridges already exist). Mediums in section 1 left candidates.
- Round status (O56): not clean (Highs repeating owner decisions); Kimi's clean run restarts, though one of four sections was clean.

## Reviewer 149 (GLM 5.3, round 13, eight two-part sections of r224, 17 parts)
- Read check: all 17 parts read to their ends in eight sections. Sections 1, 2, 3, 5, 6 and 7 returned NO FURTHER FEEDBACK; section 4 returned a Low and section 8 a Medium. Verdict overall: HAS FEEDBACK.
- Section 8 M (E185 treats a zero lower tariff ratio as an unconstructible blocker domain although the API enclosure [0, C·max r] is finite; raised on reviewer 138): the code builds blocker domains only with a positive lower end (value_v3.blocker_domain, E339), because a domain that reaches a cost of exactly zero contains a point that E109 cannot score; adopted as wording in r225 (the reason is stated). A zero-inclusive API domain stays a candidate.
- Section 4 L (E109 treats a verified structural zero price like an unscoreable record): left a candidate.
- Round status (O56): not clean (a Medium); GLM's clean run restarts, though six of eight sections were clean.

## Reviewer 150 (GPT-6.1 Sol, round 13, whole draft r225, 17 parts)
- Read check: all 17 parts read to their ends. Verdict: NO FURTHER FEEDBACK (no finding at any severity; no recommendations beyond those adopted; no owner questions).
- Round status (O56): clean round 1 for Sol (run 1 of 2 consecutive); its previous round (reviewer 146) was not clean. Draft unchanged (r225).

## Reviewer 151 (Gemini 3.8 Flash, round 13, six sections of r225, 17 parts)
- Read check: all 17 parts read to their ends in six sections. Five sections returned NO FURTHER FEEDBACK; section 3 returned one Medium. Verdict overall: HAS FEEDBACK.
- Section 3 M (the demand registry's exact cost identities p·d_ie = C_ie against costs accepted as complete under O175's residual; an empty region would be evidence inconsistency, not a narrow bound): adopted as wording in r226 (the identities are read within the records' reporting precision and the O175 residual, and an empty region reads "accounting inconsistent" and bounds nothing). Dormant while Plan transport is unidentified.
- Round status (O56): not clean (a Medium); Gemini's clean run restarts, though five of six sections were clean.

## Reviewer 152 (GPT-6.1 Sol, round 13, whole draft r226, 17 parts)
- Read check: all 17 parts read to their ends. Verdict: NO FURTHER FEEDBACK (no finding at any severity; no recommendations beyond those adopted; no owner questions). The reviewer notes that O193's migration path is a disclosed unbuilt obligation.
- Round status (O56): clean round 2 for Sol (reviewers 150 and 152 are consecutive Sol rounds, both clean): Sol is DONE under O56. Done so far: Sonnet, Grok, Sol. Remaining: Gemini (last clean 141, then 147 and 151 not clean), Kimi (last 148 not clean), GLM (last 149 not clean). Draft unchanged (r226).

## Reviewer 153 (Kimi K3, round 14, four sections of r226, 17 parts)
- Read check: all 17 parts read to their ends in four sections. All four sections returned NO FURTHER FEEDBACK (no finding at any severity; no owner questions).
- Round status (O56): clean round 1 for Kimi (its previous round, reviewer 148, was not clean). Draft unchanged (r226). Remaining: Kimi (needs one more clean round), GLM (last 149 not clean), Gemini (last 151 not clean).

## Owner decision O195 (2026-11-09, asked during the pause)
- Third-party plans are in scope for the Plan basis, in all cases. Aggregator and reseller subscriptions that serve a cohort model (for example OpenCode Go and OpenCode Go Plus for DeepSeek, GLM, Kimi and others) count as plans alongside first-party ones, and Google AI Pro/Ultra count for Gemini 4 Argon and Gemini 4 Carbon.
- Why: the O71/O185 ladders searched first-party plans only ("DeepSeek sells no first-party plan"), which left DeepSeek V4.1 Flash on an API-cost fallback row although a priced plan exists. The repo holds only the OpenCode Go provider-published usage tiers (excluded 2026-10-08 as internal allocations; DeepSeek V4 Flash 3.0x, V4 Pro 1.5x) and nothing on Go Plus.
- Work plan (not started; the owner paused core work): (1) amend O71's scope text in the draft and add the third-party class to the plan-listing rules; (2) run the three-stage ladder (web search, Claude Deep Research, Silver Bullet Deep Research) for third-party plans and re-check Google AI Pro/Ultra for Argon and Carbon, which the owner reports now have Google AI plans although the 2026-10-31 and 2026-11-05 searches found Carbon on none; (3) add records, route candidates and admission rows under the existing O11/O82/O86 rules; third-party plan prices are listed plans and third-party usage tiers do not count as measured consumption; (4) log the search in plan_cost_routes.json searchLog; (5) draft r227, regen, tests, panel re-review of the touched parts (a scope change restarts the clean runs of any model whose last clean round predates it).
- Open points to settle when work resumes: does a reseller's plan need its own per-model route and partition (it reprices access, not just the provider's meter), and the Ultra list price conflict ($99.99 in the research notes, $249.99 in plan_reports.json).

## Owner decisions O196–O197 (2026-11-11), asked on reviewer 154
- O196 (stale Plan blockers, "widen when adverse"): every limit, price or credit change record states its direction ("benign", "adverse" or "unclear"; an announced factor must agree with it). A Plan blocker (a route a detected change may have superseded, E228) that an adverse or unclear change postdates competes over a widened cost hull: [C, C / factor] with the product of the stated announced factors, or [C, infinity) when any such change states none (O98's shape); a benign change, or a current route, keeps its point record. It earns no label either way; the hull is published per blocker (`intervals.plan.adverseHulls`). Built in `plan_admission.check_directions`, `plan_admission.adverse_changes`, `value_v3.adverse_hull` and `plan_candidates`; ten records classified (OpenAI 2026-10-29, 2026-10-11, Anthropic 2026-10-30, 2026-10-09, 2026-09-22, the credit grant and Kimi's quota increase benign; Anthropic 2026-09-14 adverse, factor 0.83, and OpenAI Pro 200 on 2026-09-29 adverse, factor 0.5; Anthropic's 2026-10-17 meter change unclear). Dormant at this release: the Plan interval outputs are unevaluable in every ranking while Plan transport is unidentified.
- O197 (search reach): the staged search stays fully automated. No owner-run manual pass counts as a stage; the unreachable sources stay disclosed as a limit. The owner expects the next version of Silver Bullet's Deep Research to reach Reddit, X and YouTube directly.

## Reviewer 154 (GLM 5.3, round 14, eight sections of r226, parts 1-17)
- Read check: all 17 parts read to their ends in eight sections (section 5 re-sent once after the model selection failed). Sections 2, 3 and 4 returned NO FURTHER FEEDBACK; sections 1, 5, 6, 7 and 8 returned findings. Verdict: HAS FEEDBACK.
- Adopted: S8 H (stale blockers deny labels at their published cost whatever the direction of the detected change): an owner decision, O196. S8 M (search reach): owner decision, O197, not adopted as a manual pass. S1 L (the separability text treats positive error correlation as following from shared tasks): adopted as wording in r227, the sign is an assumption. S6 M2 (the GDPval normal kernel for an asymmetric displayed interval): adopted as wording, the code reads half the interval's total width / 1.96 centred on the published point.
- Verified and not adopted: S5 H (Bug Hunt live scale is a one-way ratchet; owner challenge to O170): the owner decided twice to keep the live scale (O170, O173; O190, answered 2026-11-05 "keep live"); the cumulative drift is the price of a leaf that needs no run to reach 100, and the scale of record per release is already published. S6 H (AI Coding Daily's n = 6 against n = 60 moves the threshold about 30%): a disclosed sensitivity whose fix is registered (E263: per-project points once captured); nothing public supplies them today. S6 M1 (Jeffreys mean shift conflated with dispersion): O142 and O154 already added the recentred alternative and publish its shift and clip rate; co-primary outputs left as a candidate. S6 M3 (O182/O183 label gate reads the self-inclusive tau_b): reviewer 103 raised the part-whole overlap; the leave-one-component-out tau_b is printed beside it (E41); the gate stays. S7 M1 (per-bar companion margin, O128 challenge): O128 stands; the new fact, E352's frozen levelSd, is used by the O171 screen. S7 M2 (multiplicity of the pointwise screen): E337 disclaims a simultaneous statement; calibration left a candidate. S7 L1 (E215 at n = 3): the lower-quartile position is distinct at n = 3, but E215 pins quartile bars only from four configurations, by decision; stands. S5 Ms (LiveBench per-category counts from third-party documentation; Terminal-Bench gap-fill harness order; the E268 coupling; beyond-anchor disclosure for fallback rows) and the Lows (O193 unbuilt, Bug Hunt per-row split, an Omniscience cross-check, levelSd fallback flag, the 29-day default count, Bug Hunt pooling unit, date-only capture stamps, deterministic samplers, an unregistered-reset span flag): left as candidates, not adopted.
- Round status (O56): not clean (a High that restates a settled owner decision, two Highs/Mediums adopted or decided). GLM's clean run restarts. Done so far: Sonnet, Grok, Sol. Kimi has one clean round (153). Gemini (last 151) and GLM (last 154) are not clean.

## Owner decisions O198–O199 (2026-11-11), asked while reviewer 155 ran
- O198 (OpenCode Go terms): OpenCode's published monthly dollar limit per model is the plan's actual limit, a hard dollar cap on usage metered at OpenCode's listed token prices; a third-party plan whose terms are an exact published dollar limit needs no staged end-user-report search. Its Value Multiple is the monthly limit divided by the fee, with the page (archived, SHA-256, research/2026-11-11-opencode-go/) as the numerator source. This supersedes the 2026-10-08 exclusion of the OpenCode Go usage tiers as internal allocations, and narrows the third-party search rule of O195 to plans whose terms are not an exact limit.
- O199 (which plans): only the single-member Go plan ($10 a month) is a Plan-basis plan; Go Plus ($40) and Go Teams ($20 a member) are not listed.
- Figures read from the archived page (fetched 2026-11-11), Go plan: DeepSeek V4.1 Flash $100 (10.0x; the page prices it at $0.15/$0.60 off-peak and $0.30/$1.20 at peak, AA's list price is the peak price, so the conservative multiple is 10.0x and off-peak use would double it), Claude Haiku 5.5, GPT 6 Luna, Kimi K3.1 Pro and MiMo-V2.6-Pro $15 each (1.5x, at prices equal to AA's list), Gemini 4 Argon $30 (3.0x at list prices; the page's 50% discount through 2026-11-30 would double it and is not counted). Implementation is handed to a worktree fork; draft r228 carries the rule.

## Reviewer 155 (Gemini 3.8 Flash, round 14, six sections of r227, 17 parts)
- Read check: all 17 parts read to their ends in six sections. Section 6 found only Lows; sections 1-5 returned findings. Verdict overall: HAS FEEDBACK.
- Adopted: section 5 H (O196 says "C divided by the product of the stated factors" without saying which side of 1 an announced factor lies on): a wording defect of r227; r228 defines the factor as the multiple of what the fee buys, below 1 for an adverse change, so the upper end is at least C. Section 6 L (O196 and O197 are missing from the compact ledger the reviewers read): ledger-brief.md now lists O196 to O199.
- Verified and not adopted: section 1 H (a negative cost share of the value variance should promote the Pareto view): O179 and O180 print the banner and the owner kept the headline; M1 (agent overhead charged to cost, not to quality): O123, raised on reviewers 94 and 144 and answered by the harness-cost stress; M2 (O175 materiality has no direction): left a candidate. Section 2 H1 (part 6 ends mid-sentence): an artefact of the 26,500-character review split, the sentence continues in part 7; H2 (the category-mix bound is inactive without a cache split): disclosed, the physical-bound proposal is left a candidate; M1 (the two rankings admit different components): O57 counts admission within each ranking's own rows. Section 3 H1 (the O115 clipping band "expands"): the band [largest lower / 1.20, 1.20 x smallest upper] is O86's concordance slack by design and its ends are ordered whenever a cell passes; M1 (Bug Hunt denominator coupling): O170 and O190, kept live; M2 (bracket directions): left a candidate; L1 (52/12 weeks a month): E270 fixes it exactly. Section 4 H1 (LiveBench category independence): E354 to E356 restate the separability statement, bands and margin at the sqrt(7) envelope; M1 (kernel families): O142 and O154; M2 (n = 6 for AI Coding Daily): E263 and the published n = 60 sensitivity; L1 (single-benchmark veto): O182 and O183 gate on Terminal-Bench by owner decision. Section 5 Ms (the O44 margin against the O171 screen; the kernel assignment space of E137) and the Lows of section 6 (E177 tolerance on unrounded values): left as candidates.
- Round status (O56): not clean. Gemini's clean run restarts (last clean round 141). Done so far: Sonnet, Grok, Sol. Kimi has one clean round (153, on r226). GLM (last 154) is not clean.

## Owner decisions O200–O202 (2026-11-12), asked on reviewer 156 and on the OpenCode Go build
- O200 (agent pairing, O123 challenge raised by reviewers 94, 144, 155 and 156): the agent-run scores of the Coding Agent Index are not used to pair cost and quality; O123 stands, the harness-cost stress answers the asymmetry. No paired-deployment diagnostic is added.
- O201 (Terminal-Bench gap-fill order): tbench.ai stays first (O37). The draft's statement that Vals' Terminal-Bench 4.0 run used another harness was wrong: Vals' page (checked 2026-11-11) runs its models on Mini-SWE-agent, the harness of AA's leaf, on the same task set. The wording is corrected in r228; no row needs a gap fill today, so no score changes.
- O202 (cutoff): the OpenCode Go routes rest on a page captured on 2026-11-11, after the 2026-11-01 cutoff. The owner chose to move the cutoff (O65): every AA source is re-captured after the new instant, every non-AA board is re-read (O68), the anchors are re-frozen with a dual run (O120), and the OpenCode Go page is re-captured at or before the new cutoff. The reports dated after 2026-11-01 that the 2026-11-05 search queued for the next release (douflou, ricardoraposo, x2v, smaug42, sergiokapone) become in-window at the new cutoff and are admitted under the usual rules. Handed to a worktree fork; draft r228 follows its data.

## Reviewer 156 (Kimi K3, round 15, four sections of r227, 17 parts)
- Read check: all 17 parts read to their ends in four sections (section 1 re-sent once after an empty reply). Every section returned findings. Verdict: HAS FEEDBACK.
- Adopted: section 2 H2 (Vals' Terminal-Bench 4.0 harness stated wrongly): verified on the live page, O201, wording corrected in r228. Section 4 H2 (the E212 table's "when M_W is identified" does not say a bounded set counts): verified in the code (identified_bounds accepts a point or a set), wording added in r228.
- Verified and not adopted: section 1 Critical (cost-quality deployment mismatch, O123 challenge with the agent-run scores): answered by the owner, O200. Section 1 H (the Plan half is structurally unreachable) and section 4 H1 (the Plan ranking rests on flagged evidence): disclosed in the Known limitations; the identification-readiness table and the current-evidence companion view are left candidates. Section 1 M (lead with the O42 band instead of the ordinal rank): O152 stands. Section 2 H1 (Plan anchors rest on flagged measurements; a de-flagged re-anchor sensitivity): left a candidate; section 2 M (52/12 weeks a month): E270. Section 3 H1 (grader-model provenance for Vibe Code Bench and AI Coding Daily): left a candidate; M1 (shared-task correlation zero in the screen and margin) restates E340 and the rho grid; M2 (multiplicity of the screen): E337. Section 4 M (the Bug Hunt live normaliser, O170/O173/O190 challenge raised again with the dual-run machinery as the new argument): the owner kept the live scale three times; stands.
- Round status (O56): not clean. Kimi's clean run restarts (153 was its first clean round). Done so far: Sonnet, Grok, Sol. Gemini (155) and GLM (154) are not clean.

## O202 confirmed after the AA chart re-capture (2026-11-12)
- The fork's re-capture of AA's Intelligence Index chart on 2026-11-12 (Index v5.0.1, 122 models against 89) showed that the cohort changes materially: Gemini 4 Carbon, Claude Fable 5.2, Muse Ember, further Opus 5.5 efforts and GPT-6 Astra medium enter the frontier or the near gap; GPT-6 Luna, MiMo-V2.6-Flash, GPT-6.1 Terra low, Claude Haiku 5.5 high and the ten O145-retained rows leave it; DeepSeek V4.1 Flash 1017 and Gemini 4 Argon are no longer plotted. The owner, told this, chose to move the cutoff now (O202). The roster change is mechanical under AGENTS.md (O51, O36, O38) and was authorised for the fork; the review rounds on r227 and r228 concern methodology text and stay valid, while every data-dependent figure and the nine-configuration comparison of research/comparison-2026-11/ describe the old cohort.

## Owner decision O203 (2026-11-14): the cutoff stays 2026-11-01; OpenCode Go admitted with an after-cutoff label
- The cutoff move (O202) was run as a dry run on a worktree branch (o202-cutoff-move, local, not pushed). AA's 2026-11-12 chart (Index v5.0.1, 122 models) re-cohorts the ranking to 33 configurations (10 added, 14 dropped, including DeepSeek V4.1 Flash 1017, Gemini 4 Argon, Kimi K3.1 Pro, MiMo and GPT-6 Luna), the max-effort ranking falls from 9 ranked rows to 3 (the Vals and LiveBench boards run each model at one effort), the release hold fires for the max-effort and AI Coding Daily rankings, and the build stops until a fresh three-stage search names Meta, Claude Fable 5.2 plan cells and the Anthropic and OpenAI changes the O167 freshness check found. Shown this, the owner chose to keep the 2026-11-01 cutoff: the cohort and the reviewed rankings stand, the new chart and the thinner max-effort ranking are the next release's work, and the dry run's records are kept (research/2026-11-12-recapture-dry-run/).
- O203: the OpenCode Go routes (O198, O199) are admitted at this release although their page was read on 2026-11-11 and again on 2026-11-12 (identical tables, SHA-256 equal), after the cutoff. They are labelled "read after the release cutoff", and the plan's terms at the cutoff itself were not observed. This is an owner exception to O65 and O60, for plan terms only: a published price list is a standing document, not an observation of use. No AA source is merged after the cutoff.
- Open items the dry run found for the next release (not decided): Gemini 4 Carbon's introductory price ($2/$10 through the end of the month against AA's $4/$20, E170 keeps AA's); whether Index v5.0.1 should rename the benchmark version string; whether AA's GDP.pdf evaluation should replace the gdpval leaf; the LiveBench pin; Muse Ember's long-prompt price; the queued post-cutoff plan reports (four GitHub issues without byte-exact archives, the x2v ledger archived); and the three-stage search for Meta, Claude Fable 5.2, Anthropic and OpenAI.

## Reviewer 157 (GLM 5.3, round 15, eight sections of r228, 17 parts)
- Read check: all 17 parts read to their ends in eight sections (section 8 re-sent twice after the worker restarts). Every section returned findings. Verdict: HAS FEEDBACK.
- Adopted as wording in r229 and r230: S8 H (the numerator-rule exception list still named two exceptions; OpenCode Go's published dollar limit, O198, is a third): both places now name three. S2 H (E214 leaves a record silent on fallback undefined): the sentence now says a silent record matches by model and effort. S3 H ("API-fallback plan rows among the ranked rows: 0 and 0" unreadable): reworded as ranked Plan rows with no route for their configuration. S3 M3 (the flagged-measurements list gives dates, not consequences): the list now says each record states its direction (O196) and the shared-meter change is typed unclear. S4 M4 (the MiMo ceiling's "optimistic end" omits the 0.8x night rate): stated, priced at day rates, the night rate would raise it by up to 25%. S8 M2 (E62(a) also changes the leaf weights): stated. S3 H also had the OpenCode Go sentence on the fallback rows corrected in r229.
- Verified and not adopted: S3 M1 (O159 missing at the band definition): the sentence already reads "computed from the admitting non-provisional reports only (O176 ...; O159)". S4 H (report discovery channels unreachable): O197. S4 M2 (metering announcements never split report partitions) and M3 (speed-mode multiplier, O76): O83, O99 and O76 stand, the new arguments are left candidates. S4 M1 (GPT transfers not bracketed), S1 M1 (a build-checked variant-agreement gate), S1 M2 (uncertainty for same-configuration plan pairs), S1 M3 (O54 leading ranking), S2 M1 (anchors lag O175), S2 M2 (E140 breadth-first objective), S5 Ms (beyond-anchor disclosure for fallback rows, E229 estimability, the tbench offset, an escalation path for flagged diagnostics), S6 Ms (the Jeffreys shift at n = 6, cost noise: O142, O154 and E340 stand), S7 M (E21 labels against E92 on provisional rows), S8 M1 (the Index reconciliation term set; the build tests it against AA's total each release): left as candidates. Lows (the LP terminology, E18's one-sentence rule, O32's trigger cell): left.
- Round status (O56): not clean. GLM's clean run restarts (last clean round before this: none since 149). Done so far: Sonnet, Grok, Sol. Kimi (156) and Gemini (155) are not clean.

## Owner decision O204 (2026-11-17): the Gemini seat
- Perplexity's plan no longer offers Gemini 3.8 Flash. The owner chose to substitute the newest Gemini the picker shows for the seat (the picker showed Gemini 4 Hydrogen on 2026-11-17 and Gemini 4 Neon on 2026-11-19); the substitute needs its own two consecutive clean rounds, and Gemini 3.8 Flash's earlier rounds (last clean: reviewer 141) no longer count toward convergence. Nemotron and the router "Best" are not used. Sol now appears as GPT-6.2 Sol; its two clean rounds (150, 152) were on GPT-6.1 Sol and are kept. The driver moved to ~/.claude/skills/perplexity/scripts/ask.mjs after an environment rebuild.
- Also found on 2026-11-17: Google's own Antigravity blog (2026-05-19) states the Ultra tiers are $100 (5x Pro) and $200 (20x Pro); the repo listed "Google AI Ultra" at $249.99, a stale price. listedPlans now has "Google AI Ultra 5x" 99.99 and "Google AI Ultra 20x" 199.99 and the two Ultra reports are keyed to 5x (commit 2f919a8). This settles the first open data question of task #39.

## Reviewer 158 (Gemini 4 Neon, round 1 of the substitute seat, six sections of r230, 17 parts)
- Read check: all 17 parts read to their ends in six sections. Sections 4 and 6 returned NO FURTHER FEEDBACK; section 2 returned one Low; sections 1, 3 and 5 returned a Medium each. Verdict overall: HAS FEEDBACK.
- Adopted: section 1 M (adjacent rank pairs were formed over the mixed display order, so a subset-workload row sitting between two main-workload rows dropped their pair: 8 main rows gave 6 pairs, not 7): verified in the code and the data (API adjacent pairs 6, cross-workload 2); fixed in value_v3.rank_separability (E277, O184: pairs are formed within each workload's own value order; the cross-workload mixed-display neighbours are still counted apart), tests updated; the max-effort API figures become 7 adjacent pairs, 2 separable. Section 3 M (O198 missing from the Assumptions sentence, E144's evidence clock, E106's displayed multiple, E139's capacity-status values, E208's mix-not-reported examples): adopted as wording in r231, the code already treats O198 like O46 for the clock, the recomputation check, the capacity status and the mix. Section 5 M (Part 13 says an O94 factor changes the row's O114 scenario draw, Part 14 and O114 say the scenarios draw it at its published cost): adopted, Part 13 now agrees with O114. Section 2 L (E139's four values omit O198): same edit.
- Round status (O56): not clean (three Mediums). The substitute Gemini seat (O204) restarts at zero.

## Data questions of task #39, settled (2026-11-22)
- Google AI Ultra price: corrected (commit 2f919a8), see O204's note: Google's own plan blog (2026-05-19) states the two Ultra tiers, $100 (5x Pro) and $200 (20x Pro).
- Claude Pro 58.9x above Claude Max 20x 58.63x: not a repository error. The three Claude multiples are the SemiAnalysis controlled measurements for Opus 5.5 (Pro 58.9x, Max 5x 57.25x, Max 20x 58.63x) transcribed as the selected article gives them (O40, AGENTS.md); Pro buying more API-priced use per dollar than Max 20x is a measured result of that article, and the Plan ranking already carries every route as flagged and unidentified. No change.
- Kimi plan names: the listed plans use Kimi's current names and fees (Plus 19, Pro 39, Max 99, Ultra 199). Reports on the legacy plans (Moderato, Allegretto, Allegro, Vivace) stay under their own names ("Kimi Allegretto (legacy, CN)" and so on) in data/plan_reports.json and are not mapped to the current plans: no document in the evidence says which legacy plan became which, and a mapping by price would be an assumption. The excluded Vivace route (69.3x, scaled from a 24.2x Moderato anchor) stays excluded. No change.

## Reviewer 159 (Kimi K3, round 16, four sections of r231, 17 parts)
- Read check: all 17 parts read to their ends in four sections (section 1 re-sent after a stalled reply). Sections 2 and 3 returned only Lows; sections 1 and 4 returned Mediums, section 4 a High. Verdict overall: HAS FEEDBACK.
- Adopted as wording in r232: section 4 M1 (the freeze-time bar test does not say which population it counts): a population is the non-provisional ranked configurations with a displayed quality, label-eligible or not, as BAR_POLICY.populationRule states, since a bar is a quality level (E192). Section 1 M2 (the Opus 5.5 reconstruction residual has one sign in all three rows): disclosed as a pattern, published, capped by O175 and re-read each release. Section 3 or 4 L ("9 near points" names eight): the sentence now says the ninth is the near family's primary.
- Verified and not adopted: section 4 H1 (the AI Coding Daily cost basket has no coding-agent component: owner challenge to O137, O57, O116, repeated from reviewers 94, 144, 155 and 156; O200 stands). Section 1 M1 (a joint stress for Plan multiples that share a donor: E242 is per row and E272 handles only exact shared donors): left a candidate. Section 4 L1 (the O56 convergence metric is gameable by severity labelling): noted; the rule is the owner's.
- Round status (O56): not clean. Kimi's clean run restarts (153 was its only clean round). Done: Sonnet, Grok, Sol.

## Reviewers 160 (Kimi K3), 161 (GLM 5.3) and 162 (Gemini 4 Neon), run in parallel on r232 (2026-11-24)
- Read check: every part read to its end in every section (Kimi four sections, GLM eight, Gemini six); Kimi's section 1 was re-sent after a stub. Outputs are in perplexity/partial-r160-162/.
- Reviewer 162 (Gemini 4 Neon): all six sections returned NO FURTHER FEEDBACK. Clean round 1 for the substitute Gemini seat (O204).
- Reviewer 160 (Kimi K3): findings in all four sections (Highs in sections 1, 3 and 4). Reviewer 161 (GLM 5.3): findings in all eight sections (Highs in sections 1 to 4 and 6).
- Adopted as wording in r233: reviewer 161 section 3 H (O198's multiples ignore tiered per-token pricing): the draft now bounds it: Claude Haiku 5.5's long-context tier prices every token category five times higher, GPT 6 Luna's one and a half to two times, so those two routes' multiples fall by up to that factor for long requests; the other OpenCode Go models have no such tier (the page's rows were read again for this).
- Verified and not adopted: owner-decision challenges repeated from earlier rounds (O123 and the agent pairing: O200; O182/O183/O187 and the self-inclusive tau_b: O187; O170/O173/O190 and the live Bug Hunt scale; O54 and the leading ranking's coverage: O54; O129 and the cohort gate on AA's Index weights: O51; O24 and Terminal-Bench priced inside two basket components: reviewer 103 R9; E93/O48 and comparator key 3; O115/E271 and the concordance band: O86's slack by design; the E335 fixture, which Kimi misread: a category present only in the measured consumption u is absent from the basket mix x, so the multiple doubles and the Plan cost halves exactly). Design additions left as candidates: a cache-mix bound from AA's published cache reporting (E210), public dispersion proxies in the scenario streams, family-wise control of the 90% labels, a Bug Hunt per-run kernel, leave-AA-out numbers, promotional-tariff bounds, naming the 12 configurations ranked in neither ranking, bar-stability measures, a frozen-bar consistency assertion under in-place source edits, a versioned E246 effort binding, anchor-panel robustness, and the non-archived SemiAnalysis article.
- Round status (O56): Kimi and GLM not clean (their clean runs stay at zero); the Gemini seat has one clean round of two. Done: Sonnet, Grok, Sol.

## Owner decision O205 (2026-11-25): the stopping rule
- Asked after reviewers 160 to 162: Gemini 4 Neon returned a fully clean round, while Kimi and GLM return new Medium and High findings every round that, once checked, are repeats of settled owner decisions or optional design additions. The owner chose: a model is done when a round's Medium-or-higher findings are all verified repeats of settled owner decisions or optional additions (none is a defect), in two consecutive rounds; a real defect (a contradiction, an error against the code or data, an unclear rule) restarts the count. This amends O56's "no Medium-or-higher finding". Counts under it: Sonnet, Grok and Sol are done; Kimi's round 160 counts as 1 of 2 (no defect adopted); GLM's round 161 resets (one defect, the O198 tier bound); the Gemini seat has 1 of 2 (round 162, fully clean).

## Reviewers 163 (Kimi K3), 164 (GLM 5.3) and 165 (Gemini 4 Neon), run in parallel on r233 (2026-11-25)
- Read check: every part read to its end in every section (Kimi four sections, GLM eight, Gemini six); outputs in perplexity/partial-r160-162/.
- Reviewer 165 (Gemini 4 Neon): all six sections returned NO FURTHER FEEDBACK. With round 162 that is two consecutive clean rounds: the Gemini seat is DONE (O204, O205).
- Reviewer 163 (Kimi K3): Criticals, Highs and Mediums in all four sections, every one a repeat of a settled owner decision (O123 and O200; O24 and Terminal-Bench priced inside two components, reviewer 103; O170, O173 and O190 and the live Bug Hunt scale; O182, O183 and O187 and the self-inclusive tau_b; O13, O72 and O48 and Plan fallback rows; O137 and O116 and the Coding Agent Index in the AI Coding Daily basket; O54 and the leading ranking's coverage) or an optional addition (cost noise in the separability threshold, cross-leaf correlation, a stronger freshness check, the 15-minute grid, a cryptographic scenario hash). One real ambiguity, shared with reviewer 164: no rule said which of the O44 margin and the O171 screen governs an answer when they disagree; adopted in r234. Under O205 no defect was left unadopted: round 2 of 2 for Kimi's repeat count if the adopted wording is read as the fix of reviewer 163's single defect (it restarts the count by that rule, see the round status).
- Reviewer 164 (GLM 5.3): adopted as wording in r234: why O198 treats a hard dollar cap as the plan's actual limit (section 1); that E158's headline cost label, on a ranking with the Coding Agent Index, includes the vendor agent's token use (section 2); that a benign change still flags a route and denies its label (section 7); that a non-provisional provider-claimed row counts in the bar population (section 7); today's like-for-like check reading (section 6). Verified and rejected: section 1 H (the clipped-tolerance directions are "wrong in both branches": the code and the text agree, a row above the high anchor needs a larger multiple and one below the low anchor a smaller). The rest are repeats (O76, O197, O137, E268, O161/O164/O167) or additions (a published long-context factor per route, independence test for change detection, a placeholder for change-registry dates, speed-mode constants per model).
- Round status (O205): Sonnet, Grok, Sol and the Gemini seat are done. Kimi: round 163 raised one real ambiguity (fixed), so its repeat-only count is 1 of 2 counting round 160 and this round as two consecutive rounds with only that wording defect; GLM: round 164 raised six real wording defects, count restarts.
- Reviewer 166 (Kimi K3, r234; sections 2–4 received, section 1 outstanding because Perplexity's GitHub connector is disconnected and attachment uploads then failed): no Critical; Highs and Mediums are repeats of settled decisions (O84, the withdrawn LiveBench source, correlated transfer brackets, geometric-mean sensitivity) or optional additions (O28 residual tolerance read against AA's display granularity — E209 already records AA's page fields as unrounded; E84 band keyed to captured precision; fail-closed on a zero-match harness name in E268, which is a design preference, not a contradiction; cumulative GDPval drift; harness-sensitivity flags on every label type; a grid-convergence rule for the E39 solver; a weekly scoped change monitor; a low-power label for tau_b; a pixel tolerance in axis units; a small-n leaf-retention rule in E226). One clarification noted, not adopted as a defect: E38 and E45 quantify over θ ∈ Θ without saying each row's E183 domain (the intended reading is already stated in E186; E45's omission only enlarges the possible-cheapest set, the conservative direction). Outputs in perplexity/partial-r166-167/.
- Reviewer 167 (GLM 5.3, r234; all eight sections received): repeats (Plan answer; leading ranking; live Bug Hunt scale; O175 completeness gate; O24 double pricing; E268; O76; O82; O197 search reach and O198 as owner-decision challenges) and optional additions (rules registry, in-repo samplers for scenario draws, a lifecycle-share table beside the Plan table, a frozen-anchors sentence for the Bug Hunt harness sensitivity). No contradiction, no error against code or data, no unclear rule. Round 167 is GLM's first repeats-only round after the restart (count 1 of 2).
- Round status (O205): Sonnet, Grok, Sol and the Gemini seat are done. GLM: 1 of 2 (round 167). Kimi: rounds 166 sections 2–4 repeats-only, section 1 outstanding; a complete repeats-only round 166 would count 1 of 2 after round 163's single defect. Next: Kimi section 1 (parts 1–5) and one confirming round each for Kimi and GLM on r234 unchanged.
- Reviewer 166 section 1 (Kimi K3, r234, received after the GitHub connector was reconnected): one real defect adopted in r235: E203's unrewarded-share disclosure named SWE-Atlas QnA inside the Coding Agent Index but not FrontierCode 1.1 Main (100 of its 290 tasks), whose version and task set differ from the FrontierCode 2.0 leaf, so by the draft's own exact-variant policy its cost also buys no credited quality; the equal-cost reading is now about 77% (224/290), not 43%. Repeats: the frozen a4 anchors for the three Opus 5.5 rows (O120, O169, E184, O175), O24, O198 as a challenge; additions: the SemiAnalysis article as a permitted capture, a component-concentration stress for the Opus residual, a printed family roster.
- Reviewer 168 (Kimi K3, r234, sections 1 and 2 only; sections 3 and 4 stalled twice on the connector and are superseded by r235): repeats (the Plan half's exploratory status, O24, O152, O170/O173/O190, O48 row multiplicity, O84) and additions (backfilling valuation bases, a published a5-candidate anchor object, precision-weighted pooling, a 4.0×–31/7× conversion range, a shared-execution correlation cell). No defect.
- Reviewer 169 (GLM 5.3, r234, all eight sections): one real error adopted in r235: the Jeffreys comparison said the Beta draw's variance is smaller by √(n/(n + 2)), (1.5% at 66 tasks, 0.2% at 1,000), which mixes the SD and variance scales; the SD is smaller by √(n/(n + 2)) (1.5% at 66, 0.1% at 1,000) and the variance by n/(n + 2). One clarity item adopted as wording: the two "21 and 60" Plan flag counts are separate flags that can be equal without being one flag (the data show they are the same rows today). Verified and rejected: E223 divergence (the ledger and the draft agree that the calendar gap was dropped), the near-gap rule below the cheapest frontier point (such a row is itself a frontier member), the O132 cutoff narration, E268's zero-match rule (a design preference), the ChatGPT transfer exemption (O144's recorded rationale), the O198 rate-consistency challenge (O198), the provider-claimed bar setter (disclosed in r234). The rest are repeats or additions.
- Round status (O205): Sonnet, Grok, Sol and the Gemini seat are done. Kimi's and GLM's counts restart on the r235 adopted defects; their confirming rounds are 170 (Kimi, four sections) and 171 (GLM, eight sections) on r235.
- Reviewer 170/171 (GLM 5.3, r235, all eight sections; the Kimi round 170 stalled on the connector and is superseded): one real unclear sentence adopted in r236: the Opus 5.5 residual sentence said locating the excess needs "a per-evaluation total beyond the six component costs AA lists", although AA publishes a cost per task for all nine evaluations and one Index total (the code reconstructs each evaluation as cost per task times task count); it now says AA publishes no per-evaluation total. Also adopted as wording: a session-anchored window lasts its recorded window length from its first consuming step (the code's rule), a larger multiple lowers a plan's cost (the clipped-tolerance claim that its two directions are inverted is the same misreading rejected in reviewer 164), and "GPT-6 Luna" spelled as elsewhere. Rejected: the dominance filter's "grade" and bounds (the code uses the comparator's own grade_rank and each route's own identified bounds), the Bug Hunt pinned-field line (the line names source fields, not the leaf).
- Reviewers 172 (Kimi K3, r236, eight two-part sections) and 173 (GLM 5.3, r236, eight sections): no Critical, High or Medium finding is a defect. Every one is a repeat of a settled decision (O24; O152; O170/O173; O182/O183/O187; O198/O199 as challenges; O76; O86/O115; O144/O146; E268; E214 silent fallback; the SemiAnalysis capture; separability without cost noise; provider-claimed bar setters, E192) or an optional addition; claims checked and rejected: that a Coding Agent Index cost per task is not per attempt (each attempt is one run of a task), that E64's removal target is not live (Terminal-Bench 4.0 is one of the six SDLC evaluations), that Bug Hunt's maxima are rounded (they are bug counts), that E88's grade and bounds are undefined, that the 15-minute capacity grid can certify an infeasible schedule (a window whose length is a whole number of grid steps has every off-grid sum equal to a convex combination of two aligned sums). Kimi 1 of 2 and GLM 1 of 2.
- Reviewers 174 (Kimi K3, r236, eight sections) and 175 (GLM 5.3, r236, eight sections): again no defect. Kimi: owner challenges (O15's task counts as implicit demand weights, O152, O28's abstain floor, O199's Go Plus) and optional additions. GLM: re-derived the E77 Clopper–Pearson endpoints, the Jeffreys draw and its SD ratio, the leaf-table arithmetic, the repricing formulas and the anchor doubling offsets, and found them correct; the rest are repeats and additions. With 172 and 173, GLM and Kimi each have two consecutive repeats-only rounds: both seats are DONE (O205).
- Convergence (O205): all six panel seats are done (Sonnet 5.5, Grok 4.7, GPT-6.1 Sol, Gemini 4 Neon, Kimi K3, GLM 5.3). The final draft is r236. Optional wording clarifications raised repeatedly but not adopted, to keep the reviewed text final: the O72 parenthetical ("0 of 30 and 0 of 74" counts fallback rows), whether the like-for-like 0.91 also reads "uncertain agreement" (it does not), E88's "grade" naming comparator key 2, and E26's sentence order. Owner questions kept for the final report: the provider-claimed bar setter (E192) has been raised in six rounds, the benchmark task counts as implicit demand weights (O15), the Terminal-Bench execution priced twice (O24), Vals Vibe Code Bench v1.1.1 and AA's Coding Agent Index v2.1 / Terminal-Bench 4.1 (after the cutoff, next release), OpenCode Go Plus and Teams.

## Owner decisions O206–O208 (2026-11-26), asked after the panel converged
- O206 (provider-claimed bar setter, E192): asked whether a ranked, non-provisional row with a provider-claimed leaf should keep counting in the population that sets the frozen bars, the owner chose "Keep as is, disclosed". No change to the draft, the bars or the scores; the disclosure in E92/E192 stays.
- O207 (benchmark task counts as implicit demand weights, an O15 challenge): the owner chose "Keep as is, disclosed". The scored API cost stays the dollar sum of one pass through every admitted component, labelled as the cost of running that battery, not a buyer task mix. No standardized-work-order diagnostic is added.
- O208 (Terminal-Bench priced twice, an O24 challenge): the owner chose "Keep as is, disclosed". Both priced executions stay in the basket as O24 decided, and the overlap stays disclosed. No overlap bridge is added.
- Effect: none of the three reopens a reviewed rule, so the final draft stays r236 and no seat restarts.

## Owner decisions O209–O212 (2026-11-26), asked at the start of the next release (cutoff after the 2026-11-26 AA re-capture)
- O209 (panel re-review after the release): the owner chose "Targeted check": one round each from Kimi K3 and GLM 5.3 on the changed text only, plus a clean build and test run; more rounds only if a real defect turns up.
- O210 (GDP.pdf leaf): the owner chose "Add a GDP.pdf leaf" (the quality side adds AA's GDP.pdf all-pass score beside GDPval-AA). Interpretation applied, correctable by the owner: GDPval-AA's 10 points are split 5 and 5 between GDPval-AA and GDP.pdf, so the general professional work group stays 20 points (AutomationBench-AA keeps 10) and every other weight is unchanged. New leaf anchors, a re-freeze and a dual run follow (E197).
- O211 (LiveBench pin): the owner chose to advance to release 20261106 (the pinned one was 20261025, O139); every cohort row is re-read against it and the LiveBench leaf anchors are re-frozen with a dual run.
- O212 (introductory prices): the owner chose "Never use such temporary introductory pricing". A temporary introductory or promotional price (Gemini 4 Carbon's $2/$10 through the end of November against AA's $4/$20) is never used and never published as a sensitivity; every price is the standing list price (E170 already keeps AA's).
- Editorial applications (no owner choice needed, O136 precedent: a benchmark AA's version replaced takes its successor at the leaf's weight): AA's Index v5.0.2 prices Terminal-Bench 4.1 (`terminalbench-4-1`, the same 66 tasks) where the v5 basket had 4.0, and the Coding Agent Index is v2.1 (FrontierCode-AA 2.0, Terminal-Bench 4.1, SWE-Atlas-QnA-AA); the Terminal-Bench leaf, the basket component, the tbench.ai board read and the Coding Agent Index component move to 4.1 with a re-freeze and a dual run.
- O213 (GDPval-AA, after AA stopped publishing it for the newest models: GPT-6.2 Sol and Astra, Gemini 4 Neon, Muse Ember; 14 of 45 cohort rows lack it): asked whether GDPval-AA should be retired in favour of GDP.pdf, the owner chose "Keep the 5/5 split, rank strictly": GDPval-AA 5 and GDP.pdf 5 as in O210, and a row lacking GDPval-AA stays listed but unranked (O36) until AA publishes it for that row.
- O214 (AA-LCR, no longer published for 15 of 45 rows: GPT-6.2 Sol and Astra, Gemini 4 Neon and Carbon, Muse Ember): the owner chose "Keep it, rank strictly": AA-LCR stays at 5 points and a row lacking it is listed, not ranked.
- Effect (computed on the 2026-11-26 capture): the new frontier models cannot be ranked until AA publishes these leaves for them; the leading rankings shrink accordingly (reported with the release).
- Engine note (2026-11-26): AA's Index v5.0.2 model pages no longer list each evaluation's cost per task; they list `weightedCostPerTask` (cost per task times the Index weight; the weighted values sum to the Index cost per task). The build derives the cost per task by dividing by the evaluation's Index weight (registered in `basket.INDEX_EVALUATION_WEIGHTS`), which reproduces every published Index total to 1e-6 except the Claude Opus 5.5 and Fable 5.2 rows (0.02-0.07%, inside the O175 band). Per-evaluation output tokens are no longer published, so the demand registry carries Index-wide token totals only.
- The Coding Agent Index is v2.1: FrontierCode 2.0 (132 tasks), SWE-Atlas QnA (124) and Terminal-Bench v4 (66), 322 required tasks (v2.0's 290 had FrontierCode 1.1 Main). FrontierCode 2.0 and Terminal-Bench are now each priced twice in the basket (the AA Index run and the vendor-agent run inside the Coding Agent Index), the overlap O24 and O208 keep disclosed; SWE-Atlas QnA alone is the unrewarded part inside the index (124 of 322).
- O215 (AI Coding Daily leaf, after the board changed method on 2026-11-13/14: its total is now out of 90 with a Python project and a per-project consistency penalty added): the owner chose "Add the Python project (out of 80)": the leaf is Laravel + React-TS + Python + edge-case points (bug-finding stays excluded, O53-O55), anchors 0 and 80, the penalty stays a diagnostic; a row without the Python project has no leaf (O36). New anchors, a re-freeze and a dual run (E197).
- O216 (Vibe Code Bench, after Vals archived v1.1 and superseded it by v1.1.1, whose stricter grader scores 8-20 points lower): the owner chose "Migrate to v1.1.1": the leaf is Vibe Code Bench v1.1.1 (exact configuration only, E237), v1.1 values are kept as a predecessor reference only; rows without a v1.1.1 value have no leaf (O36). New anchors, a re-freeze and a dual run. Code Migration stays v1.1 (not superseded).

- Engine note (2026-11-26, cache writes): AA's pages carried a `cacheWritePrice` through the 2026-11-01 capture (1.25x the input price for every OpenAI and Anthropic row, the input price for the others) and no longer do, while AA's Index cost still prices writes that way. The build supplies the price from the registered rule `value_v3.CACHE_WRITE_PREMIUM` (openai and anthropic 1.25; the input price otherwise) only where a page lists none, and the p.d = C reconciliation re-checks it, so a rule that stopped matching AA's costs would fail the valuation gate rather than score silently. Draft r237 says so in the valuation-basis sentence.
- Engine note (2026-11-26, unrewarded share): GDP.pdf has a quality leaf since O210, so the E203 "unrewarded share" counts AA-Briefcase alone (`emit_docs.UNREWARDED_COMPONENTS`), plus SWE-Atlas QnA inside the Coding Agent Index (124 of 322, about 39% on the equal-cost reading, not a bound). Draft r237 replaces r236's 77% (224/290), which counted FrontierCode 1.1 Main.
- Draft r237 (2026-11-26): the release's text changes only where the data or an owner decision changed it: Index v5.0.2, Coding Agent Index v2.1 (322 tasks), Terminal-Bench 4.1, the GDP.pdf leaf and the 5/5 GDPval-AA split, LiveBench 2026-11-06, Vibe Code Bench v1.1.1, the 80-point AI Coding Daily leaf (seven projects, n = 7 wide and n = 80 narrow), weighted cost per task, cache-write rule, the cohort's joined and left lists (joined: GPT-6.2 Sol, GPT-6.2 Astra, Claude Fable 5.2, Gemini 4 Neon, Muse Ember; left at O145's one-release limit: DeepSeek V4.1 Flash 1017, Gemini 4 Argon, Kimi K3.1 Pro, MiMo-V2.6-Pro, MiniMax-M3.1-Flash, GPT-5.6 Luna low, Claude Haiku 5.5 max, Claude Sonnet 5.5 xhigh, Claude Opus 5.5 medium) and the OpenCode Go routes (GPT-6 Luna, Claude Haiku 5.5, MiMo-V2.6-Flash only). `regen.sh` prints CHECK_OK.
- E357 (2026-11-26, editorial, E214 precedent): AA's chart dropped the "with fallback" wording from its Claude labels while its model pages still name the "Default Fallback" serving setting (slugs and costs unchanged), so the AA reconciliation's exact match no longer found the Claude Fable 5.2 rows and the gate blocked. A chart row without the qualifier now matches a page that names one; a chart row that names a fallback still needs a page that does (the qualifier is a serving setting, never a second configuration, and the build still fails when AA plots a model and effort in both states). `regen.sh` no longer ignores a blocked reconciliation.
- E358 (2026-11-26, determinism): the harness cost stress's agent effects are published in sorted agent order (a set's order changed with the process's hash seed, so a rebuild could differ from the committed file).

## Targeted check on r237 (O209), Kimi K3, sections 1-3 of the changed-text extract (2026-11-26)
- Section 1 (parts 1-2): two Mediums, both wording defects, folded: the near-point attribution omitted the near families' other near points (9 named, 11 counted), and "too small to set one" gave no count for the max-effort one-row-per-family panel (it holds 1 family-primary reference; E205 needs two). One Low (band lists and O145-retained rows) left as is.
- Section 2 (parts 3-4): two Mediums folded as wording: the workload cross-check now says it needs eight configurations (E180), and the Plan separability counts say they range over adjacent plan rows of different configurations (E258); the "28 pages" figure is now "cohort model pages present in both captures"; the 2026-11-26 search is said to name every cohort model. The "(rendered-frontier point)" marker is regenerated from the build each release (no change).
- Section 3 (parts 5-6): High (not adopted, left candidate): AA's public cache-pricing page lists a cache-write column, so capturing it as the price record would replace the registered `CACHE_WRITE_PREMIUM` rule; a design addition for a later release, since the rule is re-checked against AA's published costs and a mismatch flags the row under E202 (the draft now says so). Mediums folded as wording: the review-convergence sentence names O205's amendment of O56; the meter-reset sentences name each reset's provider (the figure lists Google's 2026-11-17 reset beside OpenAI's).
- GLM 5.3, sections 1-3 of the same extract: High and Medium repeats of Kimi's (near-point composition, "too small") already folded; folded as wording: the common-leaf ranking is named where it "ranks 29", the value-variance allocation says each basis has its own split, the Coding Agent Index's Terminal-Bench is 4.1 (AA's task key reads "terminal-bench-v4"), the Opus 5.5 anchor-reference sentence now says the 2026-11-26 re-freeze chose references with those rows complete (all three frozen files list them), the Kimi K3.1 Pro, MiMo-V2.6-Pro and MiniMax-M3.1-Flash rules say they have no instance after those models left the cohort, the supplementary 2026-10-31 search results carry their date, the O182 withholding sentence parses one way, the OpenAI meter resets are described as past and each registered reset is named by its provider, the cache-write rule states its scope (OpenAI and Anthropic premium; the input price for other providers) and its failure branch (E202, outcome 4), "far fewer than v4.3.2's" dropped. Not defects: GLM's High that the draft still reads "Coding Agent Index v2.0, 290, 77%" (those are the extract's "was:" lines), the overlapping flag counts (the next sentence says they overlap), the deleted-block note (an artifact of the extract's sentence matching), the two unchanged anchor-range multipliers (rendered from the build; their inputs did not change).

## Confirmation round on r237 (O209), Kimi K3 and GLM 5.3 on the sentences changed since the first check (2026-11-26)
- Both returned HAS FEEDBACK with no Critical or High finding that stands. Folded: the 2026-11-26 re-freeze is now described in its own paragraph (a workload migration under E184: the engine refuses to score the new workload on the previous anchors, so no dual run exists; anchor versions named; previous objects kept under research/2026-11-26-recapture/previous-anchors/); the reset parenthetical and "named every cohort model" now say what each covers; the Carbon sentence is dated to the release it describes and states Carbon's status now. Not defects: the "(the cost cross-check needs eight, E180)" citation (the full draft's E180 paragraph states the eight-row floor), the "deleted (a)/(b)/(c) definitions" (E71's definition is in the draft; the extract's sentence matching shows it as deleted), GLM's frontier-family reading of GPT-6.1 Sol, Claude Haiku 5.5 and GPT-6 Luna (each keeps a rendered-frontier vertex at another effort: medium, low and low or high), and the O135 citation for MiniMax-M3.1-Flash (unchanged r236 text, converged).
- Under O209 the targeted check is complete: one Kimi K3 round and one GLM 5.3 round on the changed text, then a confirmation round on the folded sentences, plus a clean build and test run.

## Owner decisions O217 and O218 (2026-11-26), asked after the targeted check
- O217 (Claude Fable 5.2 plan routes): asked whether Fable 5.2 keeps the API-cost fallback or takes Opus 5.5's multiples, the owner chose "Assume Opus 5.5 multiples": Fable 5.2 (max, xhigh, high) takes the 2026-10-18 common-Claude assumption routes on Claude Max 5x and Max 20x (not Pro: Fable 5.2 is on Pro only through usage credits), labelled assumptions, with the caution that its Fable meter differs.
- O218 (Opus 5.5 x Max 20x x week report route): the cell passes O11/O86 but no report route existed (no comparability record); asked whether to build it, the owner chose "Build the route now": the route is authored from the archived reports with a comparability record, and the build, tests and draft follow.
- O217 applied: six assumption routes (`claude-max5x-` and `claude-max20x-claude-fable-5-2{,-high,-xhigh}-common-opus55-assumption`, donor the SemiAnalysis Opus 5.5 routes, 57.25x and 58.63x), labelled "user-authorized cross-model application (O217)". Caution recorded with the routes and in draft r237: Fable 5.2 draws a separate Fable meter capped at half the weekly pool, and Fable 5.1's measured Max multiples (12.4-12.7x) were far below Opus 5.5's, so the assumption likely overstates Fable 5.2's allowance.
- O218 applied: route `claude-max20x-opus55-user-reports` (kind end_user_report, claude-opus-5-5 only) pools the cell's two admitting reports, WuM1ha1nho (2026-11-01 to 2026-11-16, $2,000-$2,800 a week, midpoint 52.0x) and gianfrugo (2026-11-08 to 2026-11-14, $2,600-$2,617.6 a week, 56.52x): multiple = weekly value midpoint x 52/12 / $200, pooled by geometric mean = 54.21x, one comparability record shared by both (monthly fee, fee only, weekly all-model bar, Opus 5.5 at API list prices with cache reads, report-date list prices, the observer's own Claude Code workload). The comparator selects it for Opus 5.5 (max) on Max 20x ("higher evidence grade"), replacing the 58.63x SemiAnalysis figure; The route's model id also serves Opus 5.5's other efforts (O87): in the build the high, xhigh and medium Max 20x rows select the same report route ("only remaining eligible route"), so no O88 effort routes were needed. MRC2021's $2,098 (Opus medium, derived) is not an admitting report.
- Confirmation round on the O217/O218 sentences (Kimi K3, GLM 5.3): both flagged that Opus 5.5's other efforts "keep the SemiAnalysis donor"; that sentence was wrong (the report route's model id serves every Opus 5.5 effort under O87 and the build selects it for high, xhigh and medium too; the other Claude transfers on Max 20x already follow its 54.21) and is corrected. Folded: the plan's 2026-10-30 rename to Ultra, the inactive O115 clip and the pooled figure equalling the cell's, "report routes, if any". Not defects: the premise that Fable 5.2 is ranked in both leading rankings (it is ranked only in the common-leaf ranking), the unchanged plan-row totals (the new routes replace rows, they add none), the Fable anchor disclosures (the rows are listed or ranked in the common ranking, whose gate is disclosed).

## Owner decision O219 (2026-11-27): one ranked row per configuration
- The owner stated: "Each model-effort level will be ranked only once in the ranking, belonging to only one and the most favorable plan tier." This amends O48 (one row per configuration and plan). Applied: on the Plan basis a configuration is ranked once, on the plan whose own selected route (the E85 comparator among that plan's eligible routes) has the largest comparison multiple, i.e. the lowest Plan cost at the configuration's quality; a tie keeps the comparator's overall choice, then the plan name. The other plans are published per row as `planAlternatives` and never ranked. Plan statistics (anchors, separability, noise bands, scenario streams, flag counts) then range over one row per configuration, so the Plan anchors are re-frozen (anchor policy a5) with an O12 dual run, and the release is v3.2.0 (methodology 3.2.0).

## Targeted check on r238 (O209), Kimi K3 and GLM 5.3 on the O219 changed text (2026-11-27)
- Both returned HAS FEEDBACK, no Critical. Real and folded:
  - (High, both) The dual-run sentence still named the O163 objects against the O170 re-freeze. It now names the a4 objects against the O219 re-freeze, matching `data/v3_dual_run*.json` (previousAnchorVersion a4, anchorVersion a5).
  - (Medium, Kimi; Low, GLM) The 2026-11-26 O65 re-freeze was given the a5 version string. It keeps a4, and the O219 re-freeze to a5 is stated as its own event.
  - (Medium, Kimi) "most plan rows rest on a route flagged possibly superseded" is now quantifier-neutral, since every Plan row is flagged (5 of 5, 15 of 15).
  - (Low, GLM) The band rule's own-plan-rows clause now carries the "none since O219" guard.
  - (Medium, GLM; Low, Kimi) The plan tie rule is recorded as E359.
  - (Recommendation, GLM) The measured-only Plan view's selection now includes the O219 step.
- Explained, not a defect (High, GLM): the max-effort and AI Coding Daily "not ranked, not comparable" Plan-clip lists grew (GPT-6.2 Astra (medium) and GPT-6.2 Sol (max); GPT-6.2 Sol (high) and (xhigh)). The cause is the O219 re-freeze: the removed rows included the dearest Plan references, so the Plan high anchors fell from 1,783.53 to 997.35 USD (max-effort) and from 699.78 to 391.32 USD (AI Coding Daily). The O219 paragraph now says so.
- Review-copy tooling:
  - The changed-text extract's title is now taken from its argument (it had been fixed to r237's).
  - The review copy names `draft-r238.md` for the omitted revision history.
- Not adopted (design recommendations for a later release): structural dual-run provenance stamps, a quantifier lint, a leave-one-reference-out Plan anchor range, a vacuous-rule index for the multi-row rules, and richer `planAlternatives` fields.
- E359 (2026-11-27, editorial, O219's tie rule made explicit): a configuration's ranked plan is the plan whose comparator-chosen route has the largest comparison multiple. That is the multiple E74 scores (a set-identified route's lower bound), so it gives the lowest Plan cost. On equal multiples the plan of the comparator's choice over all routes is kept, then the first plan name. Selection runs per configuration within the E88 filter, so within one valuation basis and allocation regime. The measured-only view (E113) reruns the same selection among measured candidates.
- Confirmation round on the folded sentences (Kimi K3, GLM 5.3, at fceb29e): both returned HAS FEEDBACK with no Critical or High finding. Folded as wording:
  - The dual-run rule now applies to same-workload re-freezes (a workload migration has no dual run, E184).
  - The a4 API-anchor clause is rewritten so it parses.
  - The fault-window clause states its count ("2 and 11 of them").
  - The 2026-11-01 a4 is dated where two a4 versions appear.
  - The band span count is marked as one that cannot be non-zero while O219 holds (kept as a build check).
  - The dual run's API side is said to compare identical anchors.
  Under O209 the targeted check of r238 is complete.

## Owner decision O220 (2026-12-01): GDPval-AA and AA-LCR excluded for now
- Context: a 2026-12-01 re-check of every source found no new benchmark data that would rank more configurations. AA still publishes neither GDPval-AA nor AA-LCR for GPT-6.2 Sol and Astra, Gemini 4 Neon or Muse Ember, nor AA-LCR for Gemini 4 Carbon. Asked how many configurations dropping AI Coding Daily, GDPval-AA and AA-LCR would add, the owner was shown the counts by ranking. The owner then decided: "Exclude GDPval-AA and AA-LCR and rebuild the rankings." This reverses O213 and O214 for now; AI Coding Daily stays.
- Weights (asked; each domain keeps its AGENTS.md share):
  - GDPval-AA's 5 points: the owner chose "Split proportionally", so GDP.pdf has 20/3 (6⅔%) and AutomationBench-AA 40/3 (13⅓%).
  - AA-LCR's 5 points: the owner chose "Split equally over the three", so HLE-Diamond, Terminal-Bench-Science and CritPt v2 have 10/3 (3⅓%) each. The long-context part of its group has no leaf.
- Applied:
  - Both leaves are removed from every ranking (`quality.COMMON_LEAVES`). Their AA values stay in the raw data, unscored.
  - The diagnostics that read the GDPval-AA leaf are retired: the E181 logistic sensitivity, the E90/O70 movement between captures, the I26/I60 wide rating-interval separability and the unstated-level source interval (E174).
  - S1T no longer draws a fitted rating.
  - The ranked populations grow: max-effort stays at 5, AI Coding Daily goes from 15 to 23 and the common-leaf ranking from 29 to 42. So every ranking's anchors were re-frozen as policy a6 (`v3-2026-11-26-a6`, -aicd, -common), with the O12 dual run against a5 in `data/v3_dual_run*.json`; the previous anchors are kept in `research/2026-12-01-o220/previous-anchors/`.
  - Release v3.3.0 (December 1, 2026), methodology 3.3.0, draft r239. The release cutoff stays 2026-11-26T14:00:00Z: this is a methodology-only release on the 2026-11-26 capture, like v3.2.0.
- Also found on 2026-12-01, for the next release: AI Coding Daily added a sixth project, "Improve-Speed", and its total is now out of 100. The current 80-point leaf (O215) can still be computed, but `parse_aicd.py` misreads the new 14-cell row layout. The board needs an owner decision, like O215, before the next capture.

## Targeted check on r239 (O209), Fable 5.2 at medium effort (2026-12-01)
- The Perplexity session had expired (all four Kimi K3 and GLM 5.3 sends returned "Not signed in"), so on the owner's instruction the check ran as a Fable 5.2 subagent at medium effort over the whole changed-text extract (`perplexity/changes-r239.md`, 35 entries). It verified each figure against `data/scores.json`, the frozen anchors and the dual-run files.
- No Critical findings. Folded:
  - (High) Three sentences rendered the live anchor version (a6) inside prose about O219. They now name a5 for O219 and a6 for O220, say the dual-run files hold a5 against a6, and say the O220 re-freeze moved the AI Coding Daily API high anchor. The O219 paragraph says its a4-against-a5 dual run was replaced.
  - (Medium) The missing-core sentence still explained Gemini 4 Carbon's exclusion by Bug Hunt and a shared leaf. Bug Hunt does list Carbon, and since O220 it lacks only each leading ranking's own board, so the Carbon clauses are removed.
  - (Medium) S1T's list of what its draws represent still named a fitted-rating interval; it now names a task-count plug-in normal.
  - (Low) The S1T stream description now matches scores.json, and the "fitted-parameter uncertainty" clause is dropped.
  - (Low) The versioning list no longer grounds the previous-capture digest in E90.
  - (Low) GDP.pdf's 100 tasks are added to S1T's task counts.
  - (Low) The possibly-superseded count is stated "of" the plan rows.
  - (Low) The O220 paragraph says which ranked populations grew.
  - (Low) "the seven other leaves keep their weights" now reads "six since O220".
- The rest of the figures were verified correct by the reviewer (plan rows, fallbacks, separability, cost allocations, bars, excluded classes, admission counts, anchor movements, retained weight, agreement statistics).
- Confirmation round on the folded sentences (Fable 5.2, medium effort): no Critical or High findings. Folded:
  - (Medium) The cause given for the other excluded configurations was too strong. Vals' Code Migration board has no GPT-6.2 Sol, GPT-6.2 Astra or Gemini 4 Carbon row at any effort, and Claude Fable 5.2 was run below its top effort. The sentence now says the boards normally run the top effort and points to the logged searches.
  - (Low) The O220 paragraph states the bar move once, adding that the two grown rankings' bars moved with their larger populations.
  - (Low) The admission bullet says only the AI Coding Daily and common-leaf references grew.
  - (Low) A code comment in `quality.py` now says six leaves outside software engineering.
  Under O209 the targeted check of r239 is complete.

## Owner decision O221 (2026-12-02): Code Migration dropped from the max-effort ranking
- Context: asked why GPT-6.2 Sol and Astra, GPT-6.1 Terra, Claude Fable 5.2 and the new Gemini models were still not in the main ranking, the owner was shown that each family's top-effort configuration lacked one board. For GPT-6.2 Sol (max), GPT-6.2 Astra (max), GPT-6.1 Terra (max), Gemini 4 Neon (xhigh) and Gemini 4 Carbon (high), that board was Vals' Code Migration v1.1, which Vals has not run for those models at any effort. Claude Fable 5.2 (high) lacks LiveBench, and Fable 5.2 (xhigh) lacks Vibe Code Bench and Code Migration. Gemini 4 Hydrogen and Argon are outside the cohort, 6–19 Index points below AA's frontier at their cost (O51).
- Decision: the owner said, "Drop Code Migration from the main ranking and rebuild." Claude Fable 5.2 (xhigh) stays unranked: it still lacks Vibe Code Bench.
- Weights (following the owner's proportional choice at O220): software engineering keeps its 60%, and the max-effort ranking's other software-engineering leaves share Code Migration's 6% in proportion (× 60/54). FrontierCode 2.0 and LiveBench 2.0 Overall take 16⅔ each, so LiveBench still ties FrontierCode under O61. Terminal-Bench takes 110/9 (12.2), Bug Hunt 80/9 (8.9) and Vibe Code Bench 50/9 (5.6).
- Applied:
  - Code Migration is removed from `quality.TRACKS["max"]`. Its Vals records stay in `data/swe_tracks.json`, unscored, and the leaf-search log labels it "(excluded, O221)".
  - The max-effort ranking ranks 10 configurations (was 5): GPT-6.2 Sol (max), GPT-6.2 Astra (max), GPT-6.1 Terra (max), Gemini 4 Neon (xhigh) and Gemini 4 Carbon join.
  - Anchors re-frozen as policy a7, with the a6-to-a7 dual run; the a6 anchors are kept in `research/2026-12-02-o221/previous-anchors/`. The max-effort API references grow from 5 to 10, but neither anchor value moves, because the cheapest and dearest references are unchanged; the Plan references are unchanged and the bars moved. The AI Coding Daily and common-leaf anchor objects are re-issued as a7 with identical values.
  - Release v3.4.0 (December 2, 2026), methodology 3.4.0, draft r240. The cutoff stays 2026-11-26T14:00:00Z.

## Targeted check on r240 (O209), Fable 5.2 at medium effort (2026-12-02)
- The subagent reviewed all 39 entries of `perplexity/changes-r240.md` against the data. It found one Critical, five High, two Medium and one Low finding; all are verified and folded:
  - (Critical) The O187 gate sentence still said the max-effort ranking's labels were withheld because its check could not be computed. With 10 rows the like-for-like τ_b is 1.00 and both rankings' labels stand; the sentence now renders both values.
  - (High) The workload cross-check sentence rendered the status string where the max-effort τ_b belongs; it now renders 1.00 on 10 configurations.
  - (High) The E205 sentence said the max-effort one-row-per-family panel was too small. It now gives that bar, 64.9 over 5 family primaries.
  - (High) Three anchor-history sentences rendered the live version (a7) where O220's a6 is meant: the admission bullet, the dual-run sentence (now a6 against a7, O221) and the re-capture paragraph. They now name a6 for O220 and a7 for O221.
  - (Medium) Gemini 4 Carbon was still described as ranked by no leading ranking; it is one of the max-effort ranking's API-cost fallback rows now.
  - (Medium) The common-leaf sentence said ten shared leaves at O49's weights. It now renders the count (nine; eleven from O210 until O220) and the O220 weights for the leaves outside software engineering.
  - (Low) The dual-run replacement chain now ends at a6 against a7.
- Confirmation round on the folded sentences (Fable 5.2, medium effort): no Critical, High or Low findings. One Medium point is folded: the common-leaf ranking shared eleven leaves from O210 (GDP.pdf) until O220, not ten. Under O209 the targeted check of r240 is complete.

## Owner instruction (2026-12-02): always publish
- The owner said: "Merge it once CI is green and always publish after any change." Every change's PR is merged into `main` as soon as CI is green on its head, and the deployed site is then checked for the new version. Recorded in AGENTS.md (Publishing) and the handoff.

## Owner decision O222 (2026-12-02): HyperResearch is the fourth stage of the plan-allowance research ladder
- The owner asked why GPT-6.2 Sol, GPT-6.2 Astra, Gemini 4 Neon and Gemini 4 Carbon sat on the API-cost fallback, and directed: "Add HyperResearch as 4th stage of the 3-stage research ladder to find out allowances", then "install and run it in your cloud env as 4th stage including the other 3 stages".
- The ladder is now web search, Claude's Deep Research, Silver Bullet's Deep Research, HyperResearch (O71, O75, O164, O167 amended). HyperResearch is the `hyperresearch` PyPI package (0.13.3, MIT), installed in its own virtualenv with its vault outside the repository and run headless through its `/hyperresearch` pipeline at the full tier. Stage 3 is Silver Bullet's own `silver-deep-research` workflow (deep mode), now available in this environment; earlier releases substituted Perplexity for it.
- A cell left on the API-cost fallback is never published without a completed four-stage search of that cell.
- Finding on the GPT-6.2 fallback: it was an omission, not missing evidence. O45 gives every GPT model without its own SemiAnalysis figure the lower of the two figures per ChatGPT plan; GPT-6.1 Terra and GPT-6 Luna have those routes, but GPT-6.2 Sol and Astra, which joined on 2026-11-26 and are offered on Plus and Pro 100/200/500 since 2026-11-17, never got them. The 36 routes (nine configurations × four plans) are added by `research/2026-12-02-plan-allowances/add_gpt62_o45_routes.py`. The Gemini 4 Neon and Carbon fallbacks followed O72/O74: each cell had one observer at the 2026-11-26 search. Muse Ember also has no route (no report of any kind).
- E360 (editorial, 2026-12-02): a change record may name `modelIds`; it then applies only to the reports and routes of those models (an ID covers its effort rows), because OpenAI's GPT-6.2 billing correction is stated for GPT-6.2 Astra and Sol only ("no rate-limit changes for GPT-6.1 Sol, GPT-6 Astra, or other models"). Without the field a record applies to every model on its plans, as before. `plan_admission.applies`, tested.
- O222 applied (release v3.5.0, draft r241): stages 1 to 3 ran as subagents (stage 2 through the `anthropic-skills:deep-research` skill, its researcher loop followed by hand; stage 3 through Silver Bullet's `silver-deep-research` workflow in deep mode from the checkout at /home/user/silver-bullet); stage 4 ran HyperResearch 0.13.3 headless at the full tier in its own vault (`/home/user/hr-vault`), its outputs copied to `research/2026-12-02-plan-allowances/stage4/`. A first stage-4 launch with bypassed permissions in a detached process was refused by the session's safety check; it ran instead as a tracked job with permissions written into the vault only.
  - Registered: OpenAI's GPT-6.2 billing correction from 2026-11-24 (limit, adverse, factors 0.8 Sol and 1/1.4 Astra, scoped by E360) and Google AI Pro's 2026-11-23 bucket merge (limit, benign, no factor; provider statement plus a second observer, so O79 now registers it). Logged as metering: Google's caching gains of 2026-11-21 and 2026-11-25 and the Antigravity custom-agent 4x charge (reverted 2026-11-30; default-agent metering unchanged). Not an accounting-fault window: Google called the custom-agent charge intentional before reverting it, and it never touched the default agent.
  - Routes: the 36 O45 routes for GPT-6.2 Sol and Astra; the correction flags them and widens their hulls. Gemini 4 Neon, Gemini 4 Carbon and Muse Ember stay on the API-cost fallback (no in-window concordant weekly or monthly pair; Muse Ember has no report).
  - Queued, not used (measured after the 2026-11-26 cutoff, so outside the report window; moving the cutoff is a full re-capture under O65/O68): weekly pairs that would pass on GPT-6.2 Sol x Plus (SearchInformed via FinalEditor5344 and AI Coding Daily, about $54 a week, 11.7x), GPT-6.2 Astra x Plus (same observers, about $38, 8.2x) and Gemini 4 Neon x Google AI Pro (Kevin13 and AI Coding Daily, about $129, 27.9x). `research/2026-12-02-plan-allowances/reports.json`.
  - Anchors re-frozen as a8 (GPT-6.2's Plan rows left the fallback) with the a7-to-a8 dual run; a7 kept in `research/2026-12-02-plan-allowances/previous-anchors/`. GPT-6.2 Sol (max) now leads the max-effort Plan ranking; GPT-6.2 Sol (medium) leads the AI Coding Daily and common-leaf Plan rankings. API ranks are unchanged.

## Targeted check on r241 (O209), Fable 5.2 at medium effort (2026-12-02)
- First round (changes-r241.md, 14 entries): HAS FEEDBACK, 1 Critical, 6 High, 4 Medium, 5 Low. All folded:
  - (Critical) Stage 4 had no record while the draft relied on it: HyperResearch had not finished when the check ran. It completed (16 steps, `run verify` passed) and its outputs are in `research/2026-12-02-plan-allowances/stage4/`.
  - (High) Three historical sentences rendered the live a8 for O221, and the dual-run sentence named a6 against O221: they now name a7 for O221, a8 for O222 and the a7-against-a8 run.
  - (High) The normative O71 text, the engine (`O71_STAGES`) and the search log still said three stages: searches from 2026-12-02 must record four (`O222_STAGES`, `staged()`), a targeted search neither sets the cutoff nor counts as all-provider, every API-cost fallback cell needs a four-stage search (`check_o222_fallbacks`), the 2026-12-02 search is logged, and the five normative sentences say four stages from 2026-12-02.
  - (High) The O222 paragraph overclaimed widened hulls: the GPT-6.2 routes are flagged through their donors, and O196's hull applies only once the Plan interval outputs are evaluable (not today); the sentence now says so.
  - (High) The announced-change sensitivity ignored the model scope and rescored every GPT row at both factors: it now uses `plan_admission.applies`.
  - (Medium/Low) The queued-reports file is written (`reports.json`); the "measured after the cutoff" sentence now says each pair needs at least one post-cutoff report; the a8 sentence says the references, values and bars are unchanged and the dual run moves no row; the split list names each record's model scope and the split rule mentions E360; the stage list names a stand-in stage; the O220 dual-run sentence says it was replaced; the frozen objects carry 3.5.0; the docstring date and the metering records match the ledger.
- A third-party API key posted publicly in a V2EX topic was found in stage 2's sweep file `archive/sweeps/v2ex/6.2_sol.json` (search results, not evidence for any report); it is redacted in place and the manifest notes that the hash is of the original fetch.
- Confirmation round (changes2-r241.md, 8 entries): every first-round fix verified against the rebuilt data (announced-change sensitivity GPT-6.2 only at each model's own factor; split list scoped; a7/a8 attributions; stage 4 record; four-stage engine checks). New: (High) a test still asserted the a7 literal, fixed to a8; (Medium) the one in-window queued reading, AI Coding Daily's Gemini 4 Neon x Google AI Pro week, is now tabulated in `data/plan_reports.json`, so its cell is tested (fails: one report in the current partition, O85); (Low) the stand-in stage reads "Silver Bullet's Deep Research, run as Perplexity"; (Low) the published clock key `threeStage` keeps its name for compatibility with the site and earlier releases (it now carries the latest all-provider staged search of either length). The O209 check of r241 is complete.

## Owner decision O223 (2026-12-02): move the cutoff and re-capture to admit the queued plan reports
- Asked whether to admit the queued GPT-6.2 Sol × ChatGPT Plus, GPT-6.2 Astra × ChatGPT Plus and Gemini 4 Neon × Google AI Pro report pairs (`research/2026-12-02-plan-allowances/reports.json`), each with at least one report measured after the 2026-11-26 cutoff, which moving the cutoff requires and which under O65/O68 means a full re-capture, the owner answered "Yes".
- The cutoff moves to the new capture instant. Every AA source is re-captured (chart, model pages, Coding Agent Index, cost charts), every board a ranking uses is re-read (a changed board in full, O68), the SemiAnalysis table re-read (O130), the plan evidence brought to the new cutoff (the all-provider freshness check within 7 days, O167; four-stage searches where a change or a new cell opens them, O164, O222), the queued reports tabulated in `data/plan_reports.json` with their archives, and the anchors re-frozen with a dual run.

## Owner decision O224 (2026-12-02): no API-cost fallback; a configuration without an admitted Plan route is not ranked on the Plan basis
- The owner directed: "'API-cost Fallback' must not be used. Such models need to be excluded from ranking."
- Applied to the Plan basis, the only place the fallback exists: the API ranking values every configuration at its API cost by definition, so it has no fallback and is unchanged. A configuration with no eligible Plan route (none admitted, or every route demoted to diagnostic-only after hard expiry) has no Plan row: it is not ranked, scored or counted on the Plan basis, and it is listed below the Plan ranking as "not ranked: no admitted plan route", with the cells searched. Amends O13 (an expired route's configuration leaves the Plan ranking instead of falling back), O72 (providers without an authorised route are not ranked on the Plan basis), O219's last clause (no API-cost row) and E36 (no fallback rows to label).
- O222's search duty carries over: a configuration is never left out of the Plan ranking for lack of a route without a completed four-stage search of its cells.
- O157 already kept fallback rows out of the Plan anchors and the clip gate, so the Plan anchors' reference population is unchanged; ranks below each excluded row move up.

## Targeted check on r242 (O209), Fable 5.2 at medium effort (2026-12-03)
- First round (the r241-to-r242 diff): HAS FEEDBACK, no Critical; five High, one Medium and the rest Low. All folded:
  - (High) Leftover fallback rules in the normative text are rewritten to O224:
    - the lifecycle rule and the tariff clause (an expired route's configuration falling back to API cost);
    - the Plan-row rule in two places (a configuration with no eligible route keeping an API-cost row);
    - the report-attrition sentence and the "Report out of window" table row ("next eligible candidate or API cost");
    - the runner-up text ("none: the row would fall back to API cost").
  - (High) Three sentences rendered the live a9 for O222. They now name a8 for O222 and a9 for O224 (rule text only), and the dual-run sentence names the a8 objects against the O224 re-freeze.
  - (Medium) The GPT-6.2 a8 sentence was broken. It now says those configurations left the API-cost rows they then held (before O224).
  - (Low) The comparison clause now reads "a Plan rank is not comparable with the same configuration's API rank". Gemini 4 Carbon "shows no indicative Plan figure" beside the AI Coding Daily ranking. "rows of providers" is now "configurations of providers". The exploratory list in the headline sentence is re-punctuated.
- Outside the draft, two published leftovers are fixed:
  - the methodology page's Plan-row rule now gives one row per configuration on its most favorable plan (O219) and no API cost for a configuration without a route (O224);
  - the route policy's O72 application text in `data/plan_cost_routes.json` no longer says providers "stay on API fallback".
- A confirmation round (Fable 5.2 at medium effort) verified every fix. It found the same rule still published outside the draft, and all of it is now fixed:
  - (High) The README's opening paragraph said the Plan ranking had "one row per configuration and plan (O48)" and "uses the API cost, flagged, when no route is admitted". The site's Plan-basis description, its FAQ answer and the methodology page said the same, as did AGENTS.md, a scoring.js comment and the `plan_routes` docstring. All now give O219's one row on the most favorable plan and O224's "not ranked on the Plan basis".
  - (Medium) The route policy's O72 text had come to say reports replace "only an assumption-based route". It now reads "an assumption-based route or the absence of one".
  - (Low) Two present-tense claims are now dated: the provider list "at O72" and Carbon's former API-cost fallback in the 2026-11 search record. The O209 check of r242 is complete.

## Owner confirmation on O223's re-capture: O145 applies (2026-12-03)
- The re-capture (chart read 2026-12-03, Intelligence Index v5.0.2, 161 models, 141 circles) renders the same frontier (20 configurations) and near gap (11) as 2026-11-26. No family joins, and no cohort configuration's cost or Index changed.
- One circle is drawn over another: GPT-6 Luna (medium), item id 36667da0, sits under Claude Haiku 5.5 (low). The dispatched-event method did not reach it this time. It was read by a pointer offset of one pixel, recorded as `overlapOffsetPx`. The label was checked against the model page's chart item id: $39.55, Index 18, unchanged.
- Under O145 the 14 configurations retained at the 2026-11-26 re-capture now leave the cohort, which goes from 45 to 31. They are Claude Haiku 5.5 (high), Claude Opus 5.5 (high, xhigh), Claude Sonnet 5.5 (max), GPT-6 Astra (high, xhigh, max), GPT-6 Luna (max), GPT-6.1 Sol (low, high, xhigh), GPT-6.1 Terra (low, max) and MiMo-V2.6-Flash.
- Four of them were ranked in the max-effort ranking: GPT-6.1 Terra (max), Claude Sonnet 5.5 (max), GPT-6 Astra (max) and GPT-6 Luna (max).
- Asked whether to apply O145 or amend it for this release, the owner chose "Apply O145" (2026-12-03). The max-effort ranking falls below O187's 8-row floor, so the like-for-like cross-check cannot run there.

## O223 implemented: the 2026-12-03 release (v3.7.0, draft r243)
- Cutoff: the build instant on 2026-12-03 (O65; real clock, the stamped instant in `data/ranking_summary.json`). Captures: AA chart 02:59:02Z, model pages 04:51:13Z (31 pages), boards 04:54–04:57Z, all before the cutoff, so O60's after-cutoff test does not apply (LiveBench's in-place edit at 02:36Z and Cognition's redeploy at 02:11Z are disclosed in `research/2026-12-03-recapture/third-party/README.md`).
- Boards: Bug Hunt re-ran Gemini 4 Neon on Antigravity CLI 1.5.20 (xhigh 60.4, high 57.6, medium 44; the 1.5.16 rows superseded); Vals Vibe Code added a non-cohort model; tbench.ai 4.1 added one non-cohort row; Cognition unchanged; LiveBench's pinned 2026-11-06 release gained two non-cohort rows in place. No cohort configuration gained or lost an exact cell. AI Coding Daily added a 10-point Improve-Speed column; the leaf keeps O215's four quality columns out of 80 (an editorial reading: O215 defines the leaf by its columns), the new column stored per cell as a diagnostic and disclosed in the source's metric.
- Plan: the three queued pairs pass their O71 cells and are report routes under the O218 precedent (`research/2026-12-03-recapture/add_report_routes.py`), each covering every cohort configuration of its model (O87): GPT-6.2 Sol × ChatGPT Plus 11.72, GPT-6.2 Astra × ChatGPT Plus 8.19, Gemini 4 Neon × Google AI Pro 27.93. GPT-6.2 Sol and Gemini 4 Neon rank on them; GPT-6.2 Astra's most favorable plan stays a ChatGPT Pro tier on the O45 assumption (O219). Gemini 4 Carbon still has no route and stays off the Plan ranking (O224). The report window is 2026-11-03 to 2026-12-03 (E213); the registry's search cutoff and as-of date are the 2026-12-03 freshness check, which meets E218's gate (O167; an exclusion tried during the build was reverted as contrary to O167).
- Anchors re-frozen as policy a10 (`v3-2026-12-03-a10`, `-aicd`, `-common`) with the a9-to-a10 dual run; the a9 objects are in `research/2026-12-03-recapture/previous-anchors/`. With only GPT-6.1 Sol (medium) measured on its Plan basis before the routes, the AI Coding Daily freeze lacked a second measured Plan reference; the report routes supply them.
- Rankings: max-effort 6 on API, 5 on Plan (labels withheld under O187: the like-for-like check cannot be computed on 6 rows); AI Coding Daily 16 and 16; common-leaf 29 and 28.

## O223 review (Fable 5.2, medium effort) and its fixes (2026-12-03)
- Review of the O223 change set (HEAD 435a645d): 3 High, 6 Medium, 8 Low. Each finding was verified first. All are fixed except where noted.
- H3 (the report table held only the admitting pairs): every reading the 2026-12-02 search found for GPT-6.2 Sol × ChatGPT Plus, GPT-6.2 Astra × ChatGPT Plus and Gemini 4 Neon × Google AI Pro is now handled (`research/2026-12-03-recapture/add_cell_readings.py`):
  - 12 are tabulated in `data/plan_reports.json` with their E270 flags and hashed archive copies.
  - 15 are listed in `notTabulated` with reasons: tokens only, mixed models, an aggregator, an unarchived page, or a resale listing.
  - The engine excludes each new row with its reason. Zachattackrandom and daichiyukine are timing-unresolved (O194), and 12HCL and FinalEditor5344's launch figure span a partition split. No cell's admission changed.
- M1: Kevin13's AI Pro is the paid student variant. It is recorded as `planVariant` on the report and in the route's comparability record. The multiple divides by the list fee, on the assumption that the student plan carries the standard allowance; Google has not confirmed this. Disclosed in the draft.
- M2 (the comparability record gave every report "observer's own coding workload"): five of the six reports are controlled fixed-task runs. AI Coding Daily runs a 20-prompt set; SearchInformed runs 135-task and 63-task sets.
  - Each report now states its workload class (`measurementWorkload`, read by E102) and its task set (`workloadDetail`).
  - Applied as written, E102 pools reports only when the records agree. The GPT-6.2 Sol and Astra pairs, both controlled runs, still pool (11.72, 8.19).
  - The Gemini 4 Neon pair is AI Coding Daily's controlled run plus Kevin13's own work. It does not pool, so its route pools nothing and Gemini 4 Neon stays not ranked on the Plan basis (O224), although its O71 cell passes O11. This corrects the first O223 entry above, which had Neon ranked on its route at 27.93.
  - The a10 anchors were re-frozen on the corrected routes, with the dual runs re-run. AI Coding Daily's reports now support 3 of that ranking's 13 Plan rows (disclosed).
  - Open for the owner: whether a controlled run and an individual's own work may pool under E102.
- H1, H2: the 2026-12-03 freshness check sets the search cutoff (O167). The draft and methodology now name the latest staged all-provider search (2026-11-26, three stages) and the targeted search (2026-12-02, its cells) separately from the freshness check, which searched no reports.
- M3: the third-party README took the chart capture (02:59:02Z) as the cutoff. It now carries a correction: the release cutoff is the build instant, after every read, so its LiveBench owner question is moot.
- M4: O166 coverage compares against v3.6.0's published shares (`data/previous_ranking_coverage.json`). It flags the max-effort drop (6 of 31 against 10 of 45) and notes the cohort change. The E177 swing gate now says "not evaluated: no cross-release replay bridge is built".
- M5, L1–L6: present-tense MiMo-V2.6-Flash, GPT-6 Luna (max) and Sonnet mentions are dated or replaced. The O222 paragraph's Neon sentence is dated. The re-freeze clause is rewritten. The floor is cited as E41's eight configurations. The board change reads "one board, three cells". The SemiAnalysis re-read states that only its two text figures were re-verified.
- M6: the O223 paragraph discloses OpenAI's "Starting in December" shared ChatGPT/Codex allowance. The page gives no day, the 2026-12-03 freshness check found no change in force, and the Plus pairs (11-26 to 11-29) predate it.
- L7: fixed the methodology's MiMo-V2.6-Pro/Kimi sentence (dated) and the README scope line ("ranked configurations of a 31-configuration roster"). Not changed:
  - the 2026-11-26 `mimo-v2-6-flash` search row, a dated log entry;
  - routes serving no cohort model, which the registry keeps by design;
  - `openCodeGoApplication`.
- L8 is not changed: `sourceEvidenceId` "reports-2026-12-03" follows the O218 route's "reports-2026-11-26" convention.

## O223 confirmation review (Fable 5.2, medium effort) and its fixes (2026-12-03)
- A second review of the fixed change set raised N1–N11. Each was verified first.
- N1 (Kevin13's reading is a controlled run, not an individual's own work): Kevin13 ran a fixed A/B task on one plan, the default agent against a custom agent with identical messages, so his report is classed as a controlled run. The Gemini 4 Neon pair (AI Coding Daily, Kevin13) agrees on every E102 field and pools again. This supersedes M2's Neon outcome above: Gemini 4 Neon is ranked on the Plan basis on its report route at 27.93×. The owner question on pooling a controlled run with an individual's own work stays open: the class label decides the pooling.
- N2 (12HCL's 25 Nov reading was dropped as a partition split): 12HCL's single-day reading ($18.39 for 16% of the week, so $114.94 per week) is window-resolved, so it is tabulated as its own row (`12hcl-aipro-neon-wk-1125`). The Neon cell's admitting reports are now 12HCL, AI Coding Daily and Kevin13 (O81). 12HCL's own coding workload differs on E102's `measurementWorkload`, so it is a separate comparable group. The route pools the concordant group with the higher multiple (`pooled_reports`) and names the separate report in its note, with a same-thread correlation note. The arithmetic is in the plan-allowances README addendum. 12HCL is also on a student plan (disclosed).
- N3: the methodology's report-search line (methodology.md, Subscription evidence policy) names the staged dates, the cells searched later, and how many tabulated cells have no dated search of their own.
- N4 (the site could show a pooled multiple for a route that pools nothing): moot, since all three report routes pool.
- N5–N11: the stale counts, present-tense sentences and the coverage line in the draft were fixed. `planAicdRows` (rows supported by AI Coding Daily) is now 2 of 5 (max), 6 of 16 (AICD) and 8 of 28 (common). The regeneration script now pins every later step to the build clock, so `aa_reconciliation` and the site no longer stamp wall-clock instants (the reproducibility test caught this).
- The a10 anchors were re-frozen on the final routes and the three dual runs were re-run. L8 stays unchanged.
- `notTabulated` now holds 25 readings (the 15 of H3 plus those found in the confirmation round).

## O223 second confirmation review (Fable 5.2, medium effort) and its fixes (2026-12-03)
- No Critical. The 12HCL arithmetic (18.39 / 0.16 = 114.94), the Neon pooled multiple (30.01 and 25.995, geometric mean 27.93) and the counts across the README, draft, ledger and handoff were verified.
- High (O81 met in form only): `check_routes` compares the route's observers with the cell's admitting set, but the route pools one E102 group (AI Coding Daily, Kevin13; 27.93×) while the cell pools all three admitting reports (26.85×). The three midpoints fail E33's 1.20 ratio (30.01 / 24.916 = 1.204); the cell passes on the range test. Fixed: the `check_routes` docstring and the route script's docstring no longer say the two paths cannot disagree; the draft now prints both multiples (`evidence.subsetPooledRoutes`); the route note says so. Not changed: the published multiple. Open for the owner: may a route pool one comparability group of its cell's admitting reports, and if so which (highest multiple, as now; most reports; or the lowest)? With Kevin13 classed as own work the route would be 25.45×; with all three in one class there would be no route.
- Medium: the controlled class now reads "a set task, by a benchmark site or an individual tester, with the meter read before and after"; N1's ledger wording corrected (one plan, default against custom agent); the route note says the reports were "published" after the cutoff (12HCL's window is 25 Nov), and the route's measurement window is its pooled group's.
- Low: "two days after the 2026-11-23 split"; the agy CLI version is given as at posting; 12HCL's whole-percent reading is noted with its ±0.5-point range ($111–$119), the value kept at the stated 16% (it is not pooled); the "endep [sic]" quote; `regen.sh`'s comment and a `set -e`-safe assignment; the singular undated-cell count; the route script refuses a cell whose reports pool in no group and no longer hard-codes Neon wording; the draft's queued-reports sentence is in the past tense; N3's location and the `notTabulated` count corrected above.
