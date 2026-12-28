# Verifier report — WBS 2.1 (E370 carried stubs) + WBS 1.2b (build_inputs readers/regeneration)

Read-only verification against PLAN.md rev 50 (WBS 1.2b `PLAN.md:141-151`, WBS 2.1 `PLAN.md:182-196`, E370 `PLAN.md:97`), `notes/wbs2.1-notes.md`, `notes/decisions.md` (D-units), the executor brief/report, and git-diff hunks attributed to the brief's owned files only (parallel-lane hunks in `build_aa_metrics.py`, most of `value_v3.py`, `data/*` excluded). No repository file was modified; the only re-run of `build_inputs.py` was in a copy under `/private/tmp/w21-tree`.

## Check (1) — stub shape for the five ids: **PASS**

All five entries in `aa/aa-pages.json` (sha256 `b846ef2b…7202a88`, matching the report) are exactly `{id,url,requestedName,carried:true,capture:{observedAt},model:{slug,effort:{slug},notes:[]}}` — verified programmatically for `gpt-6.2-astra-xhigh`, `gpt-6.2-astra`, `gpt-6.1-sol`, `gpt-6.2-astra-medium`, `gpt-6.2-astra-high`: no `metrics`/`costs`/extra model keys, no `error` remaining anywhere in the file. Values trace to the Dec-17 capture (`research/2026-12-17-ember-1-1-admission/aa/aa-pages.json`, `capturedAt 2026-12-17T04:54:47Z`): `observedAt` is that document's `capturedAt`; `slug`/`aaVariant` equal both `data/aa_mapping.json` and the Dec-17 page's `model.slug`/`model.effort.slug` (asserted in `write_carried_stubs.py:44-50`); `requestedName` from mapping `displayName` (also equals the Dec-17 `requestedName`); `url` preserved from the `error` entry (= mapping/Dec-17 url). Document stamp untouched (`capturedAt 2026-12-26T23:04:25Z`, v5.1.1). `build_inputs.py` asserts every `cohort.json` id is in `pages` and the five are exact stubs (diff hunks at old :48-50 replaced; Dec-17 whole-`model` copy gone). Idempotence re-verified by me: `build_stubs` applied twice serialises byte-identical to the file on disk.

## Check (2) — `check_regime_bounds` exemption keyed on absent `releaseDate`: **FAIL** (see objection H1)

`valuerank/value_v3.py:1505-1513` skips the `modelLaunchedOn` check for **any** page with `releaseDate is None`. Demonstrated leak (run by me):

```
stub {slug,effort,notes} + wrong launched 1999-01-01        -> PASS (intended)
full-looking page {…,intelligenceIndex:50} (no releaseDate,
  not carried) + wrong launched 1999-01-01                 -> PASS  <-- exempted
page=None                                                    -> raises (correct)
page with releaseDate=2026-01-01, launched 1999-01-01        -> raises (correct)
```

The pages map passed at `value_v3.py:1219` is `{config_id: pages.get(aaSlug)}` built from models only (`:1113`), so the wrapper's `carried` flag never reaches the guard, and nothing distinguishes a stub from a truncated real page. Mitigating fact, verified: in both the Dec-26 and Dec-17 captures **0 of 36** non-carried model pages lack `releaseDate`, so no current page is wrongly exempted — but the exemption rests on that empirical accident, not an invariant ("a full captured page always carries releaseDate" is asserted nowhere in the capture path). A future AA page/root cause that drops the field would silently disable the I90 L1 guard for that model. Exact fix and test under H1.

## Check (3) — `build_inputs.py` 1.2b readers & pre-flight: **PASS**

- `LEAF_FIELD_FALLBACKS`/`leaf_field_value` (`build_inputs.py:29-46`): FrontierCode 2.0 reads `frontiercode20` → `frontierCode20`, never bare `frontiercode`; AutomationBench-AA reads `automationbenchPartialScore` only; all other labels go through the same helper (step 6 `leaves_cfg` at `:307-311`, values via `leaf_field_value`). Probed directly: new-beats-old, old-only fallback, bare-only → `None`, AutomationBench old-only → `None`, and `0.0` values preserved / null-new falls back (the `is not None` test at `:44` is correct).
- CritPt v2 entry dropped from `leaves_cfg` (only a comment at `:304-306` still names it); `aa-leaves.json` records contain no CritPt key.
- Register header date now `pages_doc["capturedAt"][:10]` (`:299`); `CLEAN_DATE` (`:23`) retained but unused there, as the plan permits. Resulting `footnote_register.json` diff is the single intended line `reviewedOn 2026-12-27 → 2026-12-26`.
- Pre-flight guard is the first code in `main()` (`:68-74`), before any write: loads the **data** manifest + capture ids, `SystemExit` (non-zero) when every capture id is present. Confirmed by `test_build_inputs_1_2b.py`'s copied-tree test (hashes the whole aa dir before/after) and by reading the order of operations. No network references in the script (grep for `urlopen|requests|socket|urllib` empty).

## Check (4) — regeneration reproducibility & cohort sha: **PASS**

Re-ran one run of `build_inputs.py` **only** in `/private/tmp/w21-tree` (copy of the research tree + the `data/` inputs it reads + Dec-17 cohort; `valuerank` symlinked because `-I` ignores `PYTHONPATH` — first attempt died `ModuleNotFoundError: valuerank`, a harness artefact, not a script defect). Exit 0, stdout counts identical to the report (`frontier 17, near 11, retained 13, mapping 41, newNotes 0, manifestNew 12, relabelled 1, vanished 0, exactAgents 30`). All ten outputs byte-identical to the worktree, including `aa-leaves.json` sha `b02d97d6…53ad16` and `missing-aa-leaves.md` sha `6854ffab…968ebac` (both match `wbs2.1-notes.md`). `aa/cohort.json` sha256 = `ce013b3cdbefe2ca8d6703948bb371e30fcb28f4f7160e240fe592c430e47002` before and after. `check_missing_fields.py` re-run: `missing-field check: OK (12 configurations, …)`, exit 0; all 12 new configurations report `missingLeaves: []` with FrontierCode/AutomationBench values read from the v5.1.1 pages.

## Check (5) — cognition fills follow D-units: **PASS**

For all five ids, `data/leaf_evidence.json` supplements are `unit: "fraction"` with `value == cognition_score(data/cognition_frontiercode.json, id)/100` (xhigh 0.4412, astra 0.4419, sol 0.3965, medium 0.422, high 0.4356; all within 1e-12), consistent with `quality.LEAF_DOMAINS["frontierCode"] == ('fraction', 0.0, 1.0)`. (The supplements' free-text `metric` field still says "(percent; …)" describing the source score — cosmetic only; the stored unit/value are correct. Those entries are the parallel f-w3d-units lane's, not w21's, and were verified as found.)

## Check (6) — targeted pytest & red-record credibility: **PASS** (one transient, explained)

Command run (three times; final state exit 0, all passed):
`.venv/bin/python -m pytest tests/test_carried_stubs.py tests/test_build_inputs_1_2b.py tests/test_build_aa_metrics.py tests/test_cognition_refresh_2026_12_27.py tests/test_value_v3.py -q`

Disclosure: the **first** full run had 1 failure, `test_build_aa_metrics.py::test_main_frontiercode_fallback_old_spelling_and_bare_never_read`, while a parallel lane was mid-edit on `build_aa_metrics.py` (mtime moved during the run; the `frontiercode20_value` helper at `build_aa_metrics.py:256-262` — the v-w1a O1 fix, not a w21-owned change; w21 correctly made no `build_aa_metrics.py` edit). Isolated re-run and all subsequent full runs pass.

Red records are behavioural where it matters: writer-absence asserts, the regime-bounds `ValueError` on the stub, the helper-absence/field-name checks, the header-date check, and the pre-flight copied-tree test (4 files written pre-guard → nothing written post-guard). The cognition test (`test_carried_stubs.py:182-211`) genuinely encodes the fraction contract and the missing-supplement stop, and is green now without weakening. Two tests are partly source-text scans (`test_carried_stubs.py:216-223` — its second assert is an `or` with a tautological disjunct, so it cannot fail on the Dec-17-string clause; `test_build_inputs_1_2b.py` header/fallback scans) — acceptable as supplementary coverage given the behavioural tests beside them; see L2.

## Check (7) — `missing-aa-leaves.md` header date: **FAIL (Low)** — it is wrong now

`missing-aa-leaves.md:3` (generated by the preamble string at `build_inputs.py:319`) says page values are "on aa-pages.json (captured 2026-12-17)". The pages are the 2026-12-26 v5.1.1 capture (`capturedAt 2026-12-26T23:04:25Z`); only the *cohort comparison* in the same sentence is Dec-17. No values are affected, but the provenance date for every regenerated figure is misstated. Exact fix under L1.

## Objections

**H1 — High — `check_regime_bounds` exemption is over-broad (`value_v3.py:1510-1511`).** As shown in check (2), any non-carried page lacking `releaseDate` silently skips the I90 L1 `modelLaunchedOn` guard. Fix: plumb the carried ids explicitly — the flag lives on the page *wrapper*, which `:1113` discards, so pass it from the caller:
```python
# value_v3.py:1499 signature
def check_regime_bounds(routes, pages, records, carried_ids=frozenset()):
    ...
    if launched is not None and model in pages and model not in carried_ids:
        page = pages[model]
        if page is None or page.get("releaseDate") != launched:
            raise ValueError(...)
# value_v3.py:1219 caller
check_regime_bounds(..., {p["id"] for p in documents["snapshot"]["pages"] if p.get("carried")})
```
(delete the `releaseDate is None` pass-branch; missing-`releaseDate` full pages then raise again, `None` pages still raise, models absent from `pages` keep today's skip per `test_value_v3.py:2563`.) Add this test beside `test_carried_stubs.py:172` (which currently encodes the leaky contract):
```python
def test_check_regime_bounds_does_not_exempt_a_full_page_missing_release_date():
    routes = [{"id": "r", "modelIds": ["gpt-6.1-sol"], "modelLaunchedOn": "1999-01-01"}]
    full = {**stub_model("gpt-6.1-sol"), "intelligenceIndex": 50}  # no releaseDate, not carried
    with pytest.raises(ValueError, match="is not AA's release date"):
        v.check_regime_bounds(routes, {"gpt-6.1-sol": full}, [], carried_ids=set())
    v.check_regime_bounds(routes, {"gpt-6.1-sol": stub_model("gpt-6.1-sol")}, [], carried_ids={"gpt-6.1-sol"})
```
Not Critical: no page in either current capture triggers the leak, and the rest of the guard is intact — but it should be fixed before the WBS 2.2/7 integration build relies on this guard.

**L1 — Low — wrong capture date in `missing-aa-leaves.md` header.** Fix `build_inputs.py:319`: replace the literal `(captured 2026-12-17)` with `f"(captured {pages_doc['capturedAt'][:10]})"` (keeping the preceding "not in the 2026-12-17 cohort" clause), add an assert in `test_build_inputs_1_2b.py` that the generated header contains `pages_doc["capturedAt"][:10]`, and regenerate once (pre-flight still permits it pre-2.2).

**L2 — Low — `write_carried_stubs.py:51-53` keeps a pre-existing stub unvalidated.** The idempotence early-`continue` means a corrupted/wrong-slug stub would survive a re-run silently; the mapping/Dec-17 asserts (`:44-50`) never re-check it. Fix: drop the early continue and always rebuild (rebuild is already byte-identical, verified above). Relatedly, tighten the tautological `or` assert in `test_carried_stubs.py:220-221` into a plain `"PREV_PAGES" not in source` check.

## Final verdict

**CONDITIONAL PASS** — checks (1), (3), (4), (5), (6) PASS with direct evidence (exact stub shape/values, readers, byte-identical regeneration in `/tmp`, cohort sha intact, fraction-contract fills, green targeted suite); check (2) FAILs as a code-quality matter (H1) and check (7) FAILs as a one-word provenance error (L1). The executor's claims in `w21-stubs.report.md`/`wbs2.1-notes.md` are accurate, including both open questions. WBS 2.1/1.2b may proceed to WBS 2.2 on the data side, but H1 should land (with its test) before the integration build treats `check_regime_bounds` as a live guard, and L1's one-line fix should ride along with the next `build_inputs.py` regeneration.

<!-- tool calls: {"ctx_read": 12, "bash": 22} -->
