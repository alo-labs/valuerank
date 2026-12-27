# Triage: WBS 3a V-loop round 1 (t-w3a-r1)

Triager: Opus 5.5, Medium effort, pinned. I did not edit the repo; this file is the only thing I wrote.
Inputs: triage/v-w3a-r1.report.md, triage/w3a-cov.report.md, PLAN.md rev 50 item 3a (lines 243-290).
Checks I ran myself: `.venv/bin/python3 -m pytest -q tests/test_coverage_20261227.py tests/test_third_party_20261227.py`
gives 13 passed. I also compared `data/bug_hunt.json` with `git show HEAD:data/bug_hunt.json`, grepped the
December builders for their Dec-17 instants, and hashed the committed web-results file.

## Objections

| # | Severity | Verdict | Reason |
|---|---|---|---|
| 1 | Low | **Reject** | Every Dec-17 read instant in the December builders is `2026-12-17T04:…`. Those are e4b :37-41 and coverage :13/:360/:624, checked by grep. The ban already covers `T04:` (and `T23:` in the coverage test), and neither new builder contains `2026-12-17T` at all. Nothing to catch. |
| 2 | Low | **Accept** | The value is right and the test guards against drift. But PLAN 3a says each `updated` "is set from the matching capture file", and here the builder hard-codes it. |
| 3 | Low | **Accept** | PLAN 3a names the chunk explicitly ("with … the new chunk name B622PqOf.js"). The built `data/swe_tracks.json` `sources.argoBench.updatedBasis` does not contain it, because the fallback string at `build_third_party.py:259` never fires (`argo/rows.json` has its own `updatedBasis`). This affects provenance text only. |
| 4 | Low | **Accept (premise corrected)** | The Verifier says "all 39 records carried, 0 fresh". That is wrong: compared with HEAD, **12 matched records are fresh** (muse-ember-1-1-high/-xhigh, gpt-6.3-astra-low, and nine claude-opus/sonnet-5-6 records). The test is vacuous for a different reason: `test_third_party_20261227.py:98` takes its baseline from `data/bug_hunt.json`, which is the builder's own output. Once the builder has run, every record therefore counts as "carried". I checked all 12 fresh notes: each ends "read/Read 2026-12-26 at f74fd0b", and none contains `2026-12-17` or `436b2f3`. So the release data is correct and only the guard is weak, which keeps this at Low. |
| 5 | Low | **Accept (partly closed)** | The results file is now at `coverage/web-search-results-2026-12-27.json`. Its sha256 `945f40bf…` is byte-identical to `/tmp/wbs3a-search/results.json`. But the recipe still points at /tmp: `inject_web_candidates.py:30` defaults to `/tmp/wbs3a-search/results.json`, and `README.md:89` and `notes/wbs3a-notes.md:138,165` still describe the file as uncommitted. Note that the whole `coverage/` directory is still untracked (`??`), so "committed" depends on the 3a commit actually being made. |
| 6 | Low | **Accept** | For first-party pages (`vulcanbench.com/models/gpt-6-astra.html`, `/benchmarks.html`) the injected reason says "not a first-party publication … publisher not registered". That is literally false. The `reject` outcome itself is correct, so only the stated reason is wrong. |

## Minimal fixes for the accepted objections (all Low, none needed for a clean round)

- **2.** `research/2026-12-27-refresh/third-party/e4b/build_third_party.py:250`: replace the literal
  `"updated": "2026-12-15"` with `"updated": json.loads((TP / "vulcan" / "capture.json").read_text())["boardUpdated"]`.
- **3.** Same file, line 259: always append the chunk name, for example
  `"updatedBasis": argo_rows["updatedBasis"] + "; data chunk B622PqOf.js (" + argo_rows["source"].split(" (")[0] + ")"`,
  or simply `+ " (data chunk B622PqOf.js)"`. Then rerun the e4b builder; only `data/swe_tracks.json` changes.
  Optionally add `assert "B622PqOf.js" in sources["argoBench"]["updatedBasis"]` to
  `tests/test_third_party_20261227.py` after line 70.
- **4.** `tests/test_third_party_20261227.py:98`: take the baseline from the v3.13.0 commit instead of the
  built file, e.g. `previous = {m["modelId"]: m for m in json.loads(subprocess.check_output(["git", "show",
  "c69cd76e:data/bug_hunt.json"], cwd=ROOT))["models"]}`. Also assert that at least one record is fresh, so
  the fresh branch is actually exercised (12 are fresh today). The builder and the carried-note rule stay as
  they are.
- **5.** `research/2026-12-27-refresh/coverage/inject_web_candidates.py:30`: change the default to
  `Path(__file__).with_name("web-search-results-2026-12-27.json")`. In `coverage/README.md:89`, use that
  path in the command. In `notes/wbs3a-notes.md:138,165`, record that the file is committed, with its sha256 `945f40bf…`.
- **6.** `research/2026-12-27-refresh/coverage/inject_web_candidates.py:50`: when the candidate's host is the
  leaf's own board domain, emit a reason like "the board's own page; carries no exact-configuration value
  of this leaf for <config> (coverage cell: <status>)" instead of the "publisher not registered" boilerplate.
  Then rerun the injection and apply; `leaf-searches.json` and `leaf_evidence.json` hashes will change.

## Problems the Verifier missed (Critical/High/Medium)

None found. I checked:
- The Bug Hunt output is correct against HEAD. Of the 39 matched records, 12 are fresh with clean notes. The 8 notes that
  still say `2026-12-17`/`436b2f3` (gpt-6-luna-low/medium/high, muse-ember-1-1, gpt-6.3-astra and its
  -medium/-high/-xhigh) are byte-identical to HEAD with unchanged `fixedOf105`. That matches the carried rule
  and the Orchestrator's "verbatim" decision.
- The LiveBench and Vulcan `updatedBasis` wording matches the contract: Last-Modified instant, byte-identical
  table, no "edited in place", "was archived on 2026-12-05".
- The AICD blank-sixth-column handling (`build_coverage.py:329-333`) matches PLAN.
- Both lane test files pass (13 passed).

The one factual error in the Verifier's report is the "0 fresh records" premise under objection 4 and in check 1i,
corrected above. It does not hide any wrong output.

## Owner decisions

None of the fixes changes an owner (O-numbered) decision. Fix 4 leaves the carried-note rule as it is. Fixes 2, 3, 5
and 6 change builder text or recipe paths only. Committing the results JSON is already an Orchestrator decision, and
Frontier Leaders below the E41 floor stays with WBS 6/7.2a, as decided.

Round clean: YES
