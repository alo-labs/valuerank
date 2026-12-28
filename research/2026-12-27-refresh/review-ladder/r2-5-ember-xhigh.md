# Rung 5 (ember-xhigh), round 2 — review report

HEAD `3898f5fb` as launched; diff `6de07342..HEAD` reviewed as instructed. Triage log read first; decided findings are not re-raised below (CF1 noted once under Checked, as its accepted fix is queued between rounds).

## Findings

### 1. Low — E380 manifest says "no valuation-outside ranked rows" when an inside-only row exists, and the covering test accepts either outcome
- File: `valuerank/value_v3.py:3287,3328-3344`; `tests/test_clip_gate_valuation_outside.py:380-381`
- Defect: `valuation_flag` starts `vacuous` with detail `"no valuation-outside ranked rows on either basis (E380)"`. That status/detail is only replaced when a beyond-anchor row exists (`if beyond or rank_differs:`). An inside-anchor valuation-outside row (listed in `valuationOutsideGate` with `beyondFactor == 1.0`) therefore leaves a manifest that falsely states no such rows exist. The test covering exactly this case pins neither outcome: `gate["rows"] >= 0` (vacuous for any int) and `status in {"passed", "vacuous"}`.
- Evidence (reproduction via the test's own fixture, `active_track` fixture applied):
  ```
  subset gate rows= 0 clipped= [] outside= [('c', 1.0, 1, 1)]
  manifest {'rule': 'valuation outside gate (E380)', 'status': 'vacuous',
            'detail': 'no valuation-outside ranked rows on either basis (E380)'}
  ```
  i.e. row `c` is disclosed as valuation-outside while the manifest denies any exist. Current published data is unaffected (aicd has 0 outside entries; common/max `fired`), so this is latent in the E380 code path.
- Minimal fix: when any `outside_entries` exist but none fires, set status `passed` with a detail naming the inside-only rows (or change the vacuous detail to "no valuation-outside rows beyond an anchor…"); pin the test to the exact status/detail and `gate["rows"] == 0`.

### 2. Low — E380 "passed" detail keeps only the first passing workload/basis (residual of the F8 pattern)
- File: `valuerank/value_v3.py:3342-3344`
- Defect: the F8 fix joins every *fired* detail (`valuation_fired_details`, :3361-3362), but the passed branch is still guarded by `elif valuation_flag["status"] == "vacuous"`, so the first within-allowance workload sets the detail and later passing workloads/bases are silently dropped from the published manifest text. Status remains correct; only the detail is incomplete.
- Evidence (quoted code):
  ```python
  elif valuation_flag["status"] == "vacuous":
      valuation_flag = {"status": "passed",
                        "detail": f"{len(beyond)} valuation-outside row(s) beyond an anchor within the allowance on the {basis} basis; …"}
  ```
- Minimal fix: accumulate passed details in a list (mirroring `valuation_fired_details`) and join them; add a test where both bases pass within allowance asserting both are named.

No Critical/High/Medium findings.

## Checked and found fine

- **Round-1 fixes F1–F8 landed** (diff `6de07342..HEAD`): F1 note now derives "8 of … 10" (`methodology.md:151`, `README.md:252`); F2 each frozen file cited with its own version (`methodology.md:235-237`); F3 `if "freezing" in frozen: return frozen["freezing"] is True` (`value_v3.py:1855`); F4/F5 staged-search wording and past-tense Carbon clause (`methodology.md:163-164,205`); F6 AICD note "80 points, O236" (`site/viewmodel.py:125`, `quality.py:78`); F7 e2e now walks every `site/**/index.html`; F8 fired detail names both bases (`methodology.md:192`). CF1 (circular F1 leaf-count assertion) remains exactly as triaged — accepted, fix queued between rounds; not re-raised.
- **Tests run** (light, targeted): `test_clip_gate_valuation_outside.py` + `test_emit_docs_main.py` → 49 passed; `test_terminal_bench_plan_pricing.py` + `test_emit_docs_units.py` → 59 passed.
- **Data consistency**: all ranked rows carry exactly their track's leaf set (common 20 rows/10 leaves, max 5/11, aicd 10/12 — checked against `quality.TRACKS`); `incompleteEvidence` + ranked = cohort 41 with no overlap; `listedIndicative` ids == incomplete ids. The five E370 stubs list no AA leaves and `api.costUsd is None`, with Cognition supplements present (e.g. `gpt-6.2-astra` 0.4419, `gpt-6.1-sol` 0.3965).
- **Anchors/dual runs**: all three frozen files `v3-2026-12-28-a15*`, `frozenAt 2026-12-28`, `freezing: true`; each dual-run pairs a14→a15 with unchanged `mainWorkload`; `releaseHold.hold` false and `gates.hold` false on all three tracks; `observedAt 2026-12-28T00:10:50Z`.
- **Published figures match data**: README/methodology GPT-6.2 Sol (max) API 51.7, Muse Ember 1.1 (max) Plan 57.8, quality/bar 48.4 all reproduce from `data/scores.json` (51.66/57.76/48.43). Spot-checked `site/models/muse-ember-1-1/` and `site/models/gpt-6-2-sol/` carry the same figures.
- **Plan registry**: 275 routes, `asOf`/searchCutoff 2026-12-26, window 2026-11-28..2026-12-28; 0 unknown `donorRouteId`s; E379 stamps present on all 7 reports of the three routes with multiples unchanged (11.72/8.19/27.93) and the O127 sentence printed in `scores.md`; E371's 27 Claude 5.6 routes all grade `assumption`; E372 clones grade `assumption` at 10.92 with donor set; E375/E378 Go limits Argon $15/1.5×, Kimi K3.1 Pro and Muse Ember 1.1 (×3) $60/6.0×, DeepSeek 1017 retained at `capturedOn 2026-11-11`.
- **tb4/cohort**: `data/tb4.json` `capturePath` is the relative `data/tb4-scrape.json`, `capturedAt 2026-12-26T23:20:35.777Z`, `cohortN 41`; `research/…/aa/cohort.json` sha256 matches the PLAN literal `ce013b3c…`; `fetch_livebench.COHORT_MAP` keys == cohort ids (41, no diff either way).
- **Site links**: filesystem sweep of every `site/**/index.html` — 0 broken `/models/<slug>/` hrefs (departed slugs appear only as unlinked changelog/registry text, which is correct).
- **Derived texts**: VulcanBench partial-task note derives from `swe_tracks` records (Muse Ember 1.1 (max), 22 of 23, 84.58; no `71.94` anywhere); worked-example slugs derived and valid (`muse-ember-1-1`, `gpt-6-2-sol-high`); no stale literals (`657`, scored CritPt, old field names, "three-stage") in README/methodology.
- E380 on its merits (owner decision pending, not a finding per triage): the G-exclusion, disclosure fields, and non-holding flag behave as specified in `gateRule`; `score()` overwriting `gateRule`/`planRule` wording from current `ANCHOR_POLICY` has no published effect in `dual_run` (it publishes no anchorPolicy).

## Open questions

- E380 remains owner-pending under the merge hold (triage log) — no view taken here beyond the code defects above.
- `test_build_scores.py`'s 19 v3.13.0-fixture failures recorded in `real-7.2b/record.md` are documented as repaired in `followup-tests.md` (green runs logged there); I did not re-run that file, per the "few targeted files" limit and the round-2 triage of that item.

<!-- tool calls: {"ctx_read": 14, "bash": 39} -->
