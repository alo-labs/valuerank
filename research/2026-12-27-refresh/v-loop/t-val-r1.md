# Triage: Val-loop round 1 (val-r1.md, Validator Opus 5.5 High, HEAD cfad58e2)

Triager: Opus 5.5 Medium. Read-only; independent of the Validator and of any fixer. Everything below was checked against the committed files at cfad58e2 and origin/main (887719529), not taken from the Validator's word. Prior decisions in review-ladder/triage-log.md and v-loop/t-vl-r1.md are binding. E380 owner approval is not a finding. VulcanBench stays v4 (O230).

## Verdicts

| # | Finding | Rating | Verdict | On main? / in scope? | Reason (checked) |
|---|---|---|---|---|---|
| 1 | Listed frontier models look data-less on the site (O41) | **High** | **ACCEPT** | Pre-existing (main's `site/models/gpt-6-3-astra` page also showed "Coverage 0%"). Now it reaches all 9 Claude 5.6 rows, including `claude-opus-5-6`, which has AA's top Index (65.2). **In scope** because of the harm to the frontier leader. | `site/data/models/claude-opus-5-6.json`: `coverage.pct` 0.0, every leaf `source: null`, `plans: []`. The rendered page says "No source / no observation" on all 10 leaves and "No subscription route names this model" (model.html:59, :116). That is false: `data/scores.json` `models[]` carries the row's AA values (hle 0.759, terminalBenchV4 0.703, …), `v3.listedIndicative` gives quality 62.55 at coverage 0.9, and `data/plan_cost_routes.json` names claude-opus-5-6 45 times. Cause: `viewmodel._model_doc` gets `row=None` (only the 20 ranked rows are in `v3.rows`), so the leaf and plan docs are empty. The O41 value appears only in README.md:89 and scores.md:128. |
| 2 | Changelog misleads on rank shifts; does not say the frontier leader entered unranked | **Medium** | **ACCEPT (narrowed)** | The template that does not render `added`/`removed` was already on main. The misleading v3.14.0 entry is new. In scope. | `site/data/changelog.json` v3.14.0: 16 of 18 `rankChanges` are up (GPT-6 Luna low 29→19) and `removed` holds 11 ids, but changelog.html renders only `rankChanges`. The note (changelog.py:48) says coverage fell 29→20 but never names the 11 departures. It also never says that Claude Opus/Sonnet 5.6 and GPT-6.3 Astra are listed, not ranked, for want of VulcanBench v4. |
| 3 | E380 published as a working rule, with no "pending owner" note and no ledger entry | Low | ACCEPT (ledger only); REJECT the published-text part | New. In scope (record). | `grep -c E380 research/2026-10-19-methodology-codesign/ledger.md` = 0, while E367–E379 sit under "(pending owner ratification)" at :3281–3348. The published text needs no "pending" marker because nothing publishes before the owner answers. Under answer A the text is right, and under B it is reverted. A "pending" marker in a live release would itself be wrong after an A answer. |
| 4 | O187 withheld-label reason and O166 coverage flag absent from the site | Low | REJECT | O187 mechanism: already on main. O166: already in published docs. | The site renders no interval labels at all: no template reads `frontierStatus` or the `labelGate`. The output that issues labels (scores.md:195–306) prints the O187 reason, as O187 requires. O166 appears as a "fired" row in methodology.md:207 and scores.md:407/844/1512, and in the changelog note. Disclosure is met. |
| 5 | AGENTS.md states unratified E367/E368 as rules | Low | ACCEPT (decision-list line only) | New. In scope (record). | `git diff origin/main..HEAD -- AGENTS.md` changes line 19. The new text tags them as E367/E368 (editor numbers), not O-numbers, following the existing pattern of "(O227, E361)". PLAN.md:379 planned the edit. The O209 review accepted in t-vl-r1 O2 already covers these sentences at high tier. The remaining gap is that decision-list-draft.md does not name the AGENTS.md:19 edit as reversible. |
| 6 | Benchmarks page provenance: VulcanBench owner given as "Artificial Analysis"; AA dated to the build day | **Medium** | **ACCEPT** | Wrong owner: already on main (main's `site/data/benchmarks.json` had vulcanBench owner "Artificial Analysis"). Date gap: new (on main the stamp and chart fell on the same day). In scope: false attribution on a public page, and the release newly makes the date wrong. | `viewmodel._benchmarks` (:929–935) falls back to `("Artificial Analysis", scores.observedAt)` for every leaf not in `owners`. So vulcanBench shows owner "Artificial Analysis", but `v3.sourceClocks` says "VulcanBench (Morgan Linton)", captured 2026-12-26 and updated 2026-12-15. Every AA leaf shows 2026-12-28, the build stamp, while the chart was observed 2026-12-26T22:54:29Z (methodology.md:37). methodology.md:151 ("observed 2026-12-28", via emit_docs.py:802 `facts.scores["observedAt"]`) contradicts methodology.md:37 in the same document. |
| 7a | No record that Vals was deliberately left unrefreshed | Low | ACCEPT | New. In scope (record). | `data/swe_tracks.json` Vals is still the 2026-12-03 capture. Vals scores nowhere since O221/O225, but no refresh note says so. |
| 7b | tbench.ai `sourceUpdated` null | Low | REJECT | Already on main (null there too). | Informational. PLAN records the date, and the O60 board test passes. |
| 8a | Changelog renders "None" dates and dimensions; v3.13.0 newly among them | Low | ACCEPT | **Newly worsened**: on main, v3.13.0 showed "December 17, 2026 · 11 dimensions". At HEAD it shows "None · None dimensions". Must be fixed before publishing. | `site/changelog.py:24` `VERSION_DATES` stops at v3.10.0. `_snapshots` sets `dimensions: None` for every historic record, and changelog.html:17–18 prints them raw. Cosmetic, but a regression. |
| 8b | Departed models appear as raw slugs in older entries | Low | REJECT | Already on main (names dict). | Cosmetic. The names are unlinked by design (O8 comment in changelog.html). |
| 8c | "Evidence: Measured" on assumption-priced Plan rows | Low | REJECT | By design. | index.html:152 states the column gives the weakest grade among quality and **API** cost, and that each Plan route's grade is on the model page. |
| 8d | Home page never calls the Plan ranking exploratory | Low | REJECT | Already on main. | `planExploratory` true. The methodology page states it three times, so this is wording, unlikely to cause a wrong action. |
| 9 / OQ1 | Decision list gives the owner no E380 deadline | Low | ACCEPT | New. In scope (owner record). | PLAN.md:80–83 binds the build to 2027-01-02T22:54Z (inventory age), and a cutoff after 2027-01-04 hard-expires the SemiAnalysis routes. The E380 entry at decision-list-draft.md:7 states neither. The gates stop a stale build, so the harm is a rebuild, not a wrong publication. |
| OQ2 | Fix 1, 2, 4, 6 now or defer? | — | Answered here | — | 1, 2 and 6 are fixed now. 4 is rejected. |
| OQ3 | Mark the AGENTS.md leaf sentences pending | — | Folded into 5 | — | — |
| OQ4 | Offer the owner a combined LiveBench 20261216 + VulcanBench v5/v4-on-request choice | Low | ACCEPT as one decision-list line | — | Only the owner can decide this (O230, O211/E373). **Owner-decision flag:** acting on it would change O230/E373, so it is recorded only and nothing is implemented. |

## Minimal fixes for accepted findings

**1 (High): `valuerank/site/viewmodel.py` `_model_doc` and `templates/model.html`.**
- **Red test first**, in tests/test_site_viewmodel_pages.py:
  - Building the bundle from the committed data, `model_page(bundle, "claude-opus-5-6")` must have `summary.coverage.pct == 90` (or 0.9, matching the unit used) and an `indicative` block. That block holds the quality from `v3.listedIndicative` (≈62.55), the API and Plan indicative values, and `label == value_v3.INDICATIVE_LABEL`.
  - In tests/test_site_templates.py, the rendered page must contain "not ranked, not comparable", and its "No subscription route names this model" state must not appear while any `plan_cost_routes.json` route's model ids include the model.
- **Change**, when `row is None` and the id is in `v3["listedIndicative"]`:
  - Fill the coverage, quality and an `indicative` dict from that entry.
  - Fill the leaf docs' value and source from the source model record (the same AA fields build_scores reads; `incompleteEvidence.missing` marks the gaps).
  - Fill `plans` with the routes naming the model, unranked: no `planRank` or `planValue`, shown as "listed, not ranked".
  - In model.html, render the indicative block under O41's label.
- Regenerate the site, then run `draft_figures check`.
- No owner decision changes: this implements O41.

**2 (Medium): `valuerank/site/changelog.py`, the v3.14.0 note (line 48).**
- Append one sentence: most of the upward moves come from 11 configurations leaving the cohort (Claude Haiku 5.5 ×3, Claude Opus 5.5, GPT-6.1 Sol ×2, GPT-6.2 Astra ×4, GPT-6 Luna xhigh). Claude Opus 5.6 and Sonnet 5.6 (9 configurations, including the top of AA's Index) and GPT-6.3 Astra are listed, not ranked, because they have no VulcanBench Frontier v4 row (O36, O230).
- Optionally, render `removed` names in changelog.html.
- **Red test first**: in tests/test_wbs6_docs_2026_12_27.py (or the changelog test), assert that the v3.14.0 note contains "Claude Opus 5.6" and "no VulcanBench Frontier v4 row".

**6 (Medium): `valuerank/site/viewmodel.py` `_benchmarks` owners map (:929), and `emit_docs.py:802` plus `viewmodel.py:865`/`:1212` (`basis_notes` date).**
- Add `"vulcanBench": ("VulcanBench (Morgan Linton)", <swe_tracks VulcanBench capture date>)`.
- Date the AA leaves from the AA chart or inventory observedAt (2026-12-26), not from `scores.observedAt` (the build stamp). Make the "observed" date in the AA-dependence sentence use the same date.
- **Red tests first**:
  - In tests/test_site_viewmodel_units.py, the vulcanBench source owner is not "Artificial Analysis", and the frontierCode `observedAt` equals the inventory observedAt date.
  - In the emit_docs test, methodology's AA-dependence sentence date equals the "Chart observed" date.
- Regenerate.

**3 (Low):** add "### E380 Valuation-outside rows leave the clip-gate population (pending owner ratification)" to research/2026-10-19-methodology-codesign/ledger.md under the v3.14.0 heading, with its commits. On the owner's answer, either rename it to the O-number or record the revert.

**5 (Low):** add a decision-list-draft.md line saying that AGENTS.md:19 was edited for E367/E368 and for the dated VulcanBench clause, and that these edits revert with those decisions.

**7a (Low):** add a notes/decisions.md line saying Vals (Vibe Code Bench, Code Migration) was deliberately not re-captured because it scores in no ranking since O221/O225.

**8a (Low; regression, fix before publishing):**
- Add `"v3.11.0": "2026-12-08"` (check against the release record), `"v3.12.0"` (its release date) and `"v3.13.0": "2026-12-17"` to `VERSION_DATES` in valuerank/site/changelog.py.
- In changelog.html, omit "· N dimensions" and the date when they are null.
- **Red test**: the v3.13.0 entry has date "December 17, 2026", and the rendered changelog contains no literal "None".

**9 (Low):** in the decision-list-draft.md E380 entry, state: answer by 2027-01-02T22:54Z, or every AA source is re-captured; a cutoff after 2027-01-04 hard-expires the SemiAnalysis routes; under B the release holds and v3.13.0 stays live.

**OQ4 (Low):** one decision-list line offering the owner LiveBench 20261216 plus VulcanBench v5 (or v4 runs on request) as a combined later choice. This is owner-decision territory (O230, E373), so nothing is implemented.

## Owner decisions

- None of the accepted fixes changes an owner decision.
- OQ4 would change O230/E373 if acted on, so it is recorded only.
- E380 stays owner-pending.

## Assessor

Validator run adequate: YES. It covered the five outcomes, rebuilt docs and site byte-for-byte in a throwaway copy, recomputed the near-frontier set, checked figures across every surface, and read the live site. Each objection held up against the files. Its main miss was over-rating 4 (labels are not rendered on the site at all), and it missed that 8a is a regression from main rather than an old fault.

Round clean: NO
Validator run adequate: YES
