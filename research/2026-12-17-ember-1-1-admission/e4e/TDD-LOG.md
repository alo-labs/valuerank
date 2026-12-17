# E366 phase A TDD log

Test file: `tests/test_e366_banded_valuation.py` (new). Runner on this Mac: `/usr/bin/python3 -m pytest`
(the Homebrew 3.15 interpreter has no pytest; the system 3.9 pytest 8.4.2 runs the suite, light/targeted only).

## Red 1 — intended reason (before any code or records)

Command: `/usr/bin/python3 -m pytest tests/test_e366_banded_valuation.py -q`

Result: 10 FAILED, 1 passed (`test_a_1203_page_without_band_demand_still_reconciles_flat`
already passes because the flat path exists today — it is the guard that the
change must not break flat reconciliation).

Red excerpt:

```
E       AttributeError: module 'valuerank.value_v3' has no attribute 'reconciles_banded'
E       AssertionError: assert set() == {'anthropic-claude-haiku-5-5-banded-2026-12-17', ...}
E         Extra items in the right set: 'anthropic-claude-haiku-5-5-banded-2026-12-17' ...
E           KeyError: 'gpt-6-luna-low'
FAILED tests/test_e366_banded_valuation.py::test_luna_low_1217_page_with_its_record_is_compatible_as_captured
FAILED tests/test_e366_banded_valuation.py::test_luna_low_without_the_record_stays_unverified
FAILED tests/test_e366_banded_valuation.py::test_reconciles_banded_solves_the_band_equations
... (10 failed, 1 passed)
```

That is the intended failure: `reconciles_banded` does not exist and no banded
record is registered, so Luna low 12-17 is unverified (the E20 hold).

## Integer tolerance (stated in the test module docstring)

An implied band count must lie within `BAND_TOKEN_TOLERANCE` (relative 1e-9 of
the count, with a 1e-6-token floor) of a whole number and within [0, T]. AA
publishes category costs as binary floats derived from integer token counts
and few-decimal prices, so an exactly-solved count lands within ~1e-6 tokens
of an integer (measured <= 2e-6 tokens over the 11 flipped rows); Fable 5.2's
solutions sit ~0.15-0.85 tokens from an integer and negative on output. The
tolerance separates the two by orders of magnitude.

## Green

(appended after implementation)

## Green

Command: `/usr/bin/python3 -m pytest tests/test_e366_banded_valuation.py -q` → 15 passed.
Command: `/usr/bin/python3 -m pytest tests/test_e366_banded_valuation.py tests/test_value_v3.py -q` → all passed.

Green excerpt (targeted run):

```
...............                                                          [100%]
```

Coverage (light, touched modules only): with `test_e366_banded_valuation.py` +
`test_value_v3.py`, `valuerank/value_v3.py` coverage is 97.16% with every uncovered
line pre-existing on HEAD (HEAD with `test_value_v3.py` alone: 97.06%, same lines
shifted; the gap is covered by the full suite in CI). All new lines/branches in
`reconciles_banded`/`valuation_gate`/`_band_count` and the `assemble` scope join are
covered by the E366 tests.

Notes recorded during the run:
- Muse Ember: the brief's relayed 2/1.5 multipliers do not match the archived Meta page
  (3x on cached/input/output) and leave the base row non-integer; the page's 3/3 was
  registered and solves both rows exactly. Flagged in REPORT-PHASE-A.md.
- Differing input multipliers: a record declaring them still does not identify L_in
  (the band split across categories is unpublished, E157), so `reconciles_banded`
  returns None either way; the test asserts both forms.
