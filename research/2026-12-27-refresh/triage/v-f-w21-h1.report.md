**PASS** — report written to `/Users/shafqat/projects/valuerank-lanes/run/v-f-w21-h1.report.md` (only write; probes ran in `/private/tmp/vfw21`).

- **Check 1 (H1): PASS** — `check_regime_bounds(..., carried_ids=frozenset())` at `value_v3.py:1501` exempts only `model in carried_ids` (`:1511`); no `releaseDate is None` branch remains. Sole caller `assemble:1219` derives `{p["id"] … if p.get("carried")}` from snapshot wrappers — verified against real `aa-pages.json` (exact 5 ids, wrapper id == config id). My probes: full page missing `releaseDate` raises (default and `set()`), carried stub exempt, `None` page raises, absent model still skipped. **Revert-probe reproduced both reds exactly**: new test → `DID NOT RAISE ValueError` (the leak), updated stub test → `TypeError: unexpected keyword… 'carried_ids'`.
- **Check 2 (L1): PASS** — `build_inputs.py:319` uses `pages_doc['capturedAt'][:10]`; reverting line 3 of `missing-aa-leaves.md` to `(captured 2026-12-17)` reproduces the pre-fix sha `6854ffab…` exactly, diff = line 3 only.
- **Check 3 (L2): PASS** — no `continue` in `write_carried_stubs.py`; tmp rerun leaves `aa-pages.json` at `b846ef2b…7202a88`; corrupted-stub probe rebuilds exactly; tautological assert replaced by plain `"PREV_PAGES" not in source` (`test_carried_stubs.py:246`).
- **Check 4: PASS** — 162 passed (12+6+144), exit 0; `cohort.json` sha `ce013b3c…47002` unchanged.
- **Check 5: CONFIRMED** — `wbs2.1-notes.md:97-104` still reads both old questions as open (self-disclosed). Exact fix given in report (**O1, Low**).
- **Check 6: PASS** — fixer-window mtimes touch only owned files (+ byte-identical regeneration outputs); `test_value_v3.py` diff predates the run (E367 lane).

Objections: **O1 Low** (stale open questions, exact two-line fix supplied), **O2 Low** (no dedicated test for the caller derivation — fails closed, non-blocking). No Critical/High/Medium. v-w21-stubs blockers cleared; safe to proceed to 2.2.

<!-- tool calls: {"ctx_read": 5, "read": 3, "bash": 23, "ctx_grep": 2, "write": 1} -->
