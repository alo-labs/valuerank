# WBS 3-0 notes — rebuild the tbench.ai 4.1 scrape file

Date: 2026-12-26 capture, rebuilt 2026-12-27 (branch claude/project-thread-tepg88).
Plan: research/2026-12-27-refresh/PLAN.md rev 50, WBS 3-0 (lines 230-242).

## What was built

- `research/2026-12-27-refresh/third-party/tools/rebuild_tbench_scrape.py`
  reads `tbench/rendered-v41-rows.txt` (63 pipe-separated lines), hashes it,
  and writes `tbench/tbench-scrape-2026-12-26.json` with keys:
  - `rows`: header `["RANK","MODEL","AGENT","RESOLUTION RATE","RELEASE DATE","TOKENS","COST"]`
    plus the 63 rendered rows (7 cells each, verbatim from the txt file);
  - `scrapedAt`: `"2026-12-26T23:20:35.777Z"`;
  - `finalUrl`: `"https://www.tbench.ai/?version=4.1"`;
  - `captureMethod`: states it is rebuilt from the saved rendered rows and
    names the file: "rebuilt from the saved rendered rows in
    rendered-v41-rows.txt (sha256 dc381b59260c43c4f5f1e1ae2b1d55d85ff517b28acdbe61a4970d00a2c5fb53);
    the rendered scrape JSON itself stayed in the page".
- `research/2026-12-27-refresh/third-party/tbench/capture.json`: added one
  field `rebuiltScrape` (file, sha256, builder, sourceFile, sourceSha256);
  nothing else changed (git diff: only the `note` trailing comma and the new
  field).

`valuerank/build_tb4.py` was read (`parse_rate`, `parse_cost`, 7-cell header
near :65-67) and not edited.

## TDD evidence

Test file written first:
`research/2026-12-27-refresh/third-party/tools/test_rebuild_tbench_scrape.py`
(3 tests: header/fields/sha256 in captureMethod; 7 cells + parse_rate/
parse_cost for every row; rendered rate and ± half-width within 0.05+1e-9
of rows-v41.json on key `(f"{model} ({effort})", agent)` from the payload's
separate `model`/`effort`/`agent` fields; no `round(x, 1)` comparison).

Red (before the script/output existed):

```
cd /Users/shafqat/projects/valuerank-refresh && .venv/bin/python -m pytest research/2026-12-27-refresh/third-party/tools/test_rebuild_tbench_scrape.py -q
```

Observed: `FFF`, 3 failed, all
`AssertionError: rebuild script does not exist yet: .../rebuild_tbench_scrape.py`
(exit 1). The specified bare `python3 -m pytest ...` first failed with
`/opt/homebrew/opt/python@3.15/bin/python3.15: No module named pytest`
(system python3 has no pytest; the repo `.venv` python 3.13 has pytest 9.1.1),
so the red/green runs used `.venv/bin/python`, and equivalently
`PATH="$PWD/.venv/bin:$PATH" python3 -m pytest ...`.

Green (after implementing the script and running it):

```
cd /Users/shafqat/projects/valuerank-refresh && .venv/bin/python -m pytest research/2026-12-27-refresh/third-party/tools/test_rebuild_tbench_scrape.py -q
# ... [100%]  (3 passed, exit 0)
```

Also green via `PATH="$PWD/.venv/bin:$PATH" python3 -m pytest ... -q` (`... [100%]`, exit 0).

## Determinism

Two (in fact three) runs byte-identical:

```
python3 -I research/2026-12-27-refresh/third-party/tools/rebuild_tbench_scrape.py
shasum -a 256 research/2026-12-27-refresh/third-party/tbench/tbench-scrape-2026-12-26.json
# run 1: edb7d18aa431c738c4d7f9ef358de64cb747e48c5e8303fda7ec2b444ef6d8ad
# run 2: edb7d18aa431c738c4d7f9ef358de64cb747e48c5e8303fda7ec2b444ef6d8ad
# run 3 + cmp against run 1 copy: byte-identical
```

Output sha256 (recorded in capture.json `rebuiltScrape.sha256`):
`edb7d18aa431c738c4d7f9ef358de64cb747e48c5e8303fda7ec2b444ef6d8ad`
(64 bytes sha256; rendered source sha256
`dc381b59260c43c4f5f1e1ae2b1d55d85ff517b28acdbe61a4970d00a2c5fb53` verified
with `shasum -a 256`).

## Payload cross-check

Rendered rows with no payload key: **none** (expected: none). All 63 hit
`(f"{model} ({effort})", agent)` built from rows-v41.json's separate fields
(76 payload rows, keys unique). Max |rendered − payload| observed in a
pre-check: rate 0.05 (+4e-15 float noise), half-width 0.05 — inside
0.05+1e-9, which is why the tolerance form (not round(x,1)) is used.

## Deviations / notes

- Test runner: the specified `python3 -m pytest ...` fails on this Mac's
  system python3 (3.15, no pytest module). Used the repo venv
  (`.venv/bin/python`, pytest 9.1.1); with the venv first on PATH the literal
  specified command also passes. No test weakening.
- `capture.json` field name chosen by this lane: `rebuiltScrape` (plan says
  "add a field; change nothing else"); WBS 3a/3c read the scrape file itself,
  not this field, so the name is informational.
- No re-scrape needed; the conversion test passed, so the plan's fallback
  does not trigger.

## D-units amendment (WBS 3d, Orchestrator decision D-units, 2026-12-27)

The five E370 FrontierCode 2.0 supplements for the carried ids
(`gpt-6.2-astra-xhigh`, `gpt-6.2-astra`, `gpt-6.1-sol`, `gpt-6.2-astra-medium`,
`gpt-6.2-astra-high`) in `data/leaf_evidence.json` now use `unit: "fraction"`
with `value = Cognition percent score / 100` (rounded to 4 dp in the builder):
0.4412, 0.4419, 0.3965, 0.422, 0.4356 respectively.

Reason: FrontierCode's documented raw domain is fraction 0-1
(`valuerank/quality.py` `LEAF_DOMAINS`, E110 `clip_audit`), and
`value_v3.leaf_evidence()` applies `clip_audit` to the raw supplement value
with no unit conversion, so the previous `unit: percent` records (44.12 etc.)
were rejected (`frontierCode value 44.12 is outside its documented domain`).
Every precedent fill uses fraction. This amends the original WBS 3d
`unit: percent` specification; the `metric` literal still names the board's
percent score the fraction derives from. `valuerank/quality.py` and
`valuerank/value_v3.py` were not edited.

Builder: `research/2026-12-27-refresh/third-party/cognition/build_cognition.py`
`supplement()` now writes `round(percent / 100, 4)` with `unit: "fraction"`.
Re-run twice with `python3 -I .../build_cognition.py`: byte-identical outputs,
- `data/leaf_evidence.json` sha256 `8bd8a8f87b31304427adb15d4f37270c33d812ecc25e76a701236bf61275dffd`
- `data/cognition_frontiercode.json` sha256 `70a81fcc4cfd143f77bf3f029dc534a6f4939fa28c124e0910cd5cb1e8659a08` (unchanged by this amendment)

Every `data/leaf_evidence.json` key other than `supplements` and
`cognitionCapture` is identical to HEAD (value and canonical dump);
`supplements` gained exactly the five carried fraction records (HEAD had none).
Tests: `tests/test_cognition_refresh_2026_12_27.py` now feeds the REAL
supplements through `leaf_evidence()` (no rescaling workaround) and asserts
fraction scale, percent/100 values and no domain error; 9 passed.
Neighbour run `tests/test_value_v3.py -k "cognition or cross_source or
non_aa or supplements_fill"`: 3 passed.
