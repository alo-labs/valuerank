# Cloud test run: ValueRank v3.14.0, commit 1b6d1b80

- Commit tested: `1b6d1b807bdcbf8a1007fdf15e6c6780e8902eea` (branch `claude/project-thread-tepg88`, checked out detached), "V-loop round 3 records: reports, triage, stub-cost fix and verify; E380 revert-order note re-checked at f86cdca2". Parent `0864cba6f4e9e2d5c89f6e3cba8dc25224b3ad03`.
- Commits since the last run (f86cdca2..1b6d1b80): 0864cba6 ("E370: carried stubs take no Coding Agent Index cost, so no ranking publishes a cost for them") and 1b6d1b80 (records). 17 files changed. The code change is in `valuerank/value_v3.py` only (`assemble()`: a carried stub gets `None` instead of its Coding Agent Index record). package files and requirements are unchanged.
- Run: 2026-12-28, 10:36 to 10:43 UTC, same cloud container as the earlier runs, `VALUERANK_NOW` unset. Python 3.12.3 venv, Node v22.24.0, `npm ci` rerun, playwright 1.62.0.
- Nothing edited, committed or pushed in the repository. **`git status --short` after all runs: empty (clean tree).**

## Environment workarounds (unchanged, all outside the repository)

1. **PyPI is blocked.** pytest 9.1.1, jinja2 3.1.6 and markupsafe 3.0.3 (the repo's pins) reach the Python 3.12 venv through `PYTHONPATH=/root/.local/lib/python3.13/site-packages:/usr/local/lib/python3.13/site-packages`. No coverage or pytest-cov, so `test:py` ran as `python3 -m pytest` without `--cov --cov-report=term-missing`. **Python coverage was not measured** (GitHub CI will).
2. **Playwright wants Chromium 1234, the container has 1243, and the CDN is blocked.** `test:e2e` ran with `PLAYWRIGHT_BROWSERS_PATH` pointing at a scratch folder whose `chromium-1234` and `chromium_headless_shell-1234` symlink to the installed 1243 builds.

## Results

| Step | Exit | Pass / fail / skip | Notes |
|---|---|---|---|
| `test:py` (`python3 -m pytest`, no `--cov`) | 0 | **2460 passed**, 0 failed, 0 skipped, 2 warnings (243.6 s) | 2 more than f86cdca2 (2458), from the 2 new tests below; coverage not measured (environment) |
| `test:js` | 0 | **372 passed**, 0 failed, 0 skipped, 0 cancelled, 0 todo (21 suites) | **100% lines, branches, functions** (gate met) |
| `test:e2e` (with browser shim) | 0 | **37 passed**, 0 failed, 0 skipped, 0 cancelled, 0 todo (8 suites, 128.8 s) | |
| `verify:docs` | 0 | build:docs regenerated README.md, methodology.md, scores.md, raw-data.md (v3.14.0, methodology 3.12.0, 20 configurations); site 53 pages / 161 files; 230 figures; `git diff --exit-code` clean, porcelain clean, `python3 -m valuerank.draft_figures check` passed | |

**Failures in the code: none. Failures from the environment: none with the two workarounds above.** The 2 pytest warnings are the same two runpy `RuntimeWarning`s as in every earlier run (`valuerank.site.build` in tests/test_site_build_main.py::test_module_entry_point_generates_into_a_copy, `valuerank.value_v3` in tests/test_value_v3.py::test_module_entry_point).

## The three claims, checked against the diff from f86cdca2

I compared every changed JSON value by value at both commits, and parsed the JSON embedded in the two changed HTML pages.

### 1. "data/scores.json has exactly 15 changed values, all for the five stubs under v3Tracks.max.listedIndicative (workload, api.costUsd, plan.costUsd, now null); ranked rows, anchors, labels and release hold unchanged": **holds**

- `data/scores.json`: exactly **15 differences**, all at `v3Tracks.max.listedIndicative[24..28]`, which are `gpt-6.1-sol`, `gpt-6.2-astra-high`, `gpt-6.2-astra`, `gpt-6.2-astra-medium` and `gpt-6.2-astra-xhigh`. For each, `workload` went from `'f3102c4ac64a6a36'` to null, `api.costUsd` to null (was 485.12, 763.72, 1647.65, 387.12 and 1029.73) and `plan.costUsd` to null (was 45.04, 70.90, 152.96, 35.94 and 95.59). Nothing else in the file changed, so ranked rows, anchors, labels, gates and the hold are untouched.
- `data/ranking_summary.json` and every other file in `data/` are unchanged.

### 2. "rankings-max.json changes only 10 costAvailable values from true to false, scores.md only lines 156 to 160, rankings.json and rankings-aicd.json unchanged": **holds**

- `site/data/rankings-max.json`: exactly **10 differences**, all `coverage.costAvailable` from true to false. They cover the same five stubs in `models[18, 22, 23, 24, 25]` and `planModels[18, 22, 23, 24, 25]`.
- `site/data/rankings.json` and `site/data/rankings-aicd.json`: 0 differences.
- `scores.md`: one hunk, `@@ -156,5 +156,5 @@`, lines 156 to 160. These are the five stub rows of the Frontier Leaders listed table. Their API and Plan cost cells went from the dollar figures to `—`. Quality and coverage in those rows are unchanged (63.9 / 60%, 62.1 / 33%, 68.4 / 49%, 58.8 / 33%, 61.9 / 33%).
- **The claim leaves out two HTML pages**, though they only carry the same change: `site/rankings/frontier-leaders/index.html` and `site/index.html`. On both, the HTML outside the embedded JSON is identical. The embedded Frontier Leaders data (`rankings-data` on the ranking page, `data-track-data="max"` on the home page) has the same 10 `costAvailable` flips for the same five stubs and nothing else. The home page's other blobs (`rankings-data`, `data-track-data="aicd"`, `bughunt-data`) are unchanged.

### 3. "No existing test was changed or weakened": **holds**

The only test file touched is `tests/test_carried_stubs.py`, an existing file. The diff only adds lines: 3 imports (`date`, `basket`, `quality as q`) and 2 new test functions, `test_assemble_carried_stub_takes_no_coding_agent_index_cost` and `test_committed_outputs_give_the_five_carried_stubs_no_cost_in_any_ranking`. No line was removed. The file's 12 existing test functions are unchanged. No skip or xfail was added.

## Still open

Python coverage (the 100% gate in pyproject.toml) is unverified here; it needs GitHub CI on the pushed branch, or `pypi.org` and `files.pythonhosted.org` allowed in this cloud environment.
