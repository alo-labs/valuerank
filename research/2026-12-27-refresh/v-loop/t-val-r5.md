# Triage of Val-loop round 5 (val-r5.md, Validator Opus 5.5 High, HEAD 13ceff8f)

Triager: Opus 5.5 at Medium effort, working independently and read-only. The only file I wrote is this one. I applied the binding prior decisions: triage-log.md, t-vl-r1..r4, t-val-r1..r4, v-fixes-r1/r2, x-stubnull/v-stubnull, and round 4 clean.

## Facts checked against the repository
- **The head changes only records.** `git diff --stat 1b6d1b80 13ceff8f` shows 7 files, 260 insertions and 1 deletion: the r4 v-loop records, the cloud-verify report, 3 lines in decision-list-draft.md and 2 rows in the CSV. No code, data, site or generated-document file changed. So the cloud verify at 1b6d1b80 still covers this head.
- **The cloud verify report says what the brief says.** `release/real-7.2b/cloud-verify-1b6d1b80-report.md` (uncommitted) records test:py 2460 passed with no coverage (PyPI blocked), test:js 372 passed at 100%, test:e2e 37 passed, verify:docs clean with 230 figures, and a clean tree. Recording it as `verify-cloud-<final-sha>.md` at the final head is still the outstanding round-1 O1 fix. GitHub CI will measure Python coverage.
- **The working copy matches the brief.** `M subagent-model-scores.csv` holds this loop's run-log rows (10:46Z, 10:54Z and 11:09Z). `val-r5.md` and `vl-r5.md` are untracked.

## Ratings

| # | Finding | Rating | Decision | Already on origin/main? | Fix in scope this release? |
|---|---|---|---|---|---|
| O1 | The nine listed Claude Opus/Sonnet 5.6 rows publish indicative costs and values without the "valuation basis unverified" (E170 outcome 4) status | **Low** | ACCEPT, deferred to v3.15 | Yes, the mechanism | No: the rows are new, but the defect is not worse |
| O2 | `data/aa/aa_previous_capture.json` is stale (capturedAt 2026-11-26; described as "the capture this one replaced (I60)") | **Low** | ACCEPT, deferred | Yes | No |
| O3 | The HTML model pages of ranked Fable 5.2 rows never show "valuation basis unverified"; the flag is only in the site JSON | **Low** | ACCEPT, deferred (fold into O1's fix) | Yes | No |
| Q1 | Should O1 go into this candidate? | n/a | Answered: defer, unless the head moves for E380 anyway | n/a | n/a |
| Q2 | The `verify-cloud-<final-sha>.md` record is still to be written | Low (known) | No new finding: this is the round-1 accepted O1 fix, still due at the final head | n/a | Already in scope (records) |
| Q3 | Should the 10:46Z CSV rows go into the round-5 records commit? | n/a | Answered: yes, with all of this loop's uncommitted CSV rows (per the brief) | n/a | Records only |

### O1: Low, accepted and deferred
**Checked.**
- In `data/scores.json` at HEAD, the configuration-level `valuationGate` outcomes have 17 "compatible as captured" and 3 "valuation basis unverified", and the 3 are the ranked Fable 5.2 rows only. The listed Claude 5.6 rows carry no unverified outcome.
- `site/data/models/claude-opus-5-6*.json` has `planFlags: []`, and `site/models/claude-opus-5-6/` prints "$6,201.76 at API rates" with no flag.
- `scores.md:885` and `methodology.md:203` name only Fable 5.2. `README.md` and `scores.md` print the indicative tables with no flag.
- The normative `draft-r249.md:162` does say "the nine Claude Opus 5.6 and Claude Sonnet 5.6 rows keep outcome (4)", and the WBS 3e `check_gate.py` lists them among its 17 unverified rows.

**Already on main.** On origin/main, listed rows also never carried an E170 outcome. For example, main's `site/data/models/gpt-6-3-astra-high.json` has `planFlags: []`, and main's E170 sentence counted ranked rows only ("26 compatible…, 3 unverified"). So the emitter behaviour is unchanged. This release only puts new rows through the same path. It does not newly worsen a defect.

**Why Low.** The rows are labelled "not ranked, not comparable" (O41) and are outside every frontier and bar output (O43). No rank, band, label, anchor or ranked cost depends on them. The cost printed is AA's published figure, so it is not wrong. What is missing is the qualifier that its tariff basis is unverified. The draft discloses that, but the reader-facing summaries do not. That is a disclosure gap, and it is unlikely to lead anyone to a wrong action.

**Fix (v3.15, not this head).**
- **Change.** In `valuerank/value_v3.py`, `listed_indicative()` should carry each row's `valuationGate.outcome`. The README/scores indicative tables (`emit_docs.py` around line 1835) and the model-page view should print "valuation basis unverified" for outcome 3 or 4. The E170 sentence in the `scores.md`/methodology emitter should add a "listed rows: N unverified" clause.
- **Test that must go red first.** In a new or extended `tests/test_listed_indicative*.py`: a listed row with outcome 4 must carry the flag in `listedIndicative`, in the rendered table, and in `site/data/models/<id>.json`.
- **Record now.** Add one line to `release/decision-list-draft.md` (records only, in the round-5 records commit). It should say that the nine listed Claude 5.6 rows' outcome (4) is stated in the draft and in `check_gate` but not in the indicative tables or model pages, and that this is deferred to v3.15.
- **Owner decisions.** None changed. The fix only enforces the existing E170 and O41 rules.

### O2: Low, accepted and deferred
**Checked.**
- The file says `capturedAt 2026-11-26T02:59:01Z`. Its last commit is 1e2ad7f5 (v3.7.0).
- `raw-data.md:1165` and `value_v3.py:4740` both describe it as "the model-page capture this one replaced (I60)", which has been untrue since v3.8 or earlier.
- It is evidence metadata only and no score reads it.

**Fix (next release).** `valuerank.capture_aa` should write the previous-capture digest on every capture path, with a test that a re-capture rewrites `aa_previous_capture.json`. Alternatively, the description in `value_v3.py` and `raw-data.md` could be reworded to "last digest recorded (v3.7.0)". This does not change any owner decision.

### O3: Low, accepted and deferred
**Checked.** `grep -c unverified site/models/claude-fable-5-2/index.html` returns 0 at HEAD and 0 at origin/main. The flag is present in `site/data/models/claude-fable-5-2.json` `planFlags`, and the README table legend and `scores.md:187` disclose it. So the defect already exists on main and this release does not worsen it.

**Fix.** Do it together with O1's fix: the model-page template renders `cost.planFlags` and the valuation status, with an e2e or unit test on the Fable page that fails first.

## Owner-decision flags
None of the findings, and none of the fixes, would change an owner decision (O41, O43, O166, O187, O230 and E380 are all untouched). E380 is still owner-pending and held from merge.

## Assessor
The Validator's run was adequate for its scope. It confirmed the head is records only, rebuilt HEAD byte for byte with the pinned regen, ran a real E380 revert trial, recomputed the near-frontier set and checked leaf searches against the files, and ran the price gate and the targeted tests. Its three Lows reproduce exactly as reported.

Round clean: YES
Validator run adequate: YES
