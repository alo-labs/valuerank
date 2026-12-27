All 8 objections from `v-x4-opencode.report.md` are applied. The lane checker exits 0 (it was exit 1 with 12 failures before the fixes), and all 54 archived source files have identical SHA-256 before and after. No cell verdict or route value changed. I did not change `data/`, `valuerank/` or `tests/`.

## Red/green
- **Red:** I added the new assertions to `check_deliverables.py` first. Running `python3 -I research/2026-12-27-refresh/plan/opencode-go/check_deliverables.py` against the unfixed deliverables gave `structural failures: 12; substantive failures: 0`, exit 1. Each failure was for its intended reason, with no import or syntax errors. The failing checks were:
  - **Models:** models list wrong (Luna `…xhigh, max`).
  - **README arithmetic:** expected `41-3-3-1 = 34`.
  - **Scoping:** records lack `modelIds` and all-plans.
  - **Directions:** `neutral (supersession)` and `disputed (no route)`.
  - **Labels:** no notes-only or disposition-only label.
  - **Tracker readers:** only `gh-openusage-5` listed.
  - **Zero verdicts:** not venue-bounded in `reports.json`, the search-log note, and the README headline and Part B table.
  - **README partition sentence:** the Ember sentence was wrong.
  - **Stage 3:** `not-reached.tsv` had no header or instants, and the README claimed 11/11 without a normalization note.
- **Green:** the same command after the fixes gave `structural failures: 0; substantive failures: 0`, exit 0 (checks 26 → 44).

## Objections applied
| Sev | Fix | Evidence |
|---|---|---|
| High (Check 3) | E375 scoping added: Argon has `plans:["OpenCode Go"]` and `modelIds:["gemini-4-argon"]`, Kimi has `modelIds:["kimi-k3-1-pro"]`, Ember has `modelIds:["muse-ember-1-1"]`. | `reports.json:350-404` (`modelIds` at 362, 381, 400) |
| Medium (Check 4) | Luna list is now "low, medium, high", and the arithmetic now reads "41-3-3-1 = 34". | `search-log-entry.json:7`, `README.md:13,17` |
| Medium (Check 7) | Every zero verdict now says "among reached venues" with the unreachable venues named. The stage 3 `not-reached.tsv` has a header, ISO instants, and notes that the Reddit and LINUX DO rows are the stage-2 attempts. | `reports.json:23-95,439`, `search-log-entry.json:13,19`, `README.md:5,42,58`, `stage1/README.md:49`, `stage2/README.md:19`, `stage3/README.md:7`, `stage3/not-reached.tsv`, `stage3/write_support.py` regenerated, with README and TSV byte-identical to the generator output |
| Medium (Check 5) | I removed the basename fallback. The checker now also does the following: it checks the MANIFEST `bytes` column. It checks each change-record `source` as `<path> (SHA-256 <hex>)` pairs that resolve and hash. It asserts exact plans and models against `aa/cohort.json`. It asserts the scoping, the directions, and the venue-bounded wording. It checks the `not-reached.tsv` headers and the tracker-readers archive list. | `check_deliverables.py:19-24,60-70,111-135,~140-215` |
| Medium (Check 3) | DeepSeek and Hy4.1 directions are now `unclear`, each with an `adoption` label: "notes-only … not a partitionSplit" and "disposition-only … not a partitionSplit". | `reports.json:414-417,431-434` |
| Low | The tracker-readers record now lists all four archives, with hashes and times taken from the stage 2 MANIFEST. | `reports.json:141-190` |
| Low | The README partition sentence is restricted to Argon and Kimi; Ember is flag-only (O105). | `README.md:25,40ff` |
| Low | The stage 3 README now says 10/11 raw-exact, with the Bluesky rename quote JSON-escaped in the raw bytes and exact against the parsed text. The README stage line carries the same note. | `stage3/README.md:5`, `README.md:60` |

## Loading the records through `valuerank/`
I loaded the Argon, Kimi and Ember records through `plan_admission.profile_records()`, `splitting()` and `applies()` in a throwaway `python3 -I` snippet. DeepSeek and Hy4.1 are excluded by their notes/disposition-only label.
```
profile_records -> 3 records: [('OpenCode','limit','adverse','2026-12-26',['OpenCode Go'],['gemini-4-argon']),
 ('OpenCode','limit','benign','2026-12-26',[Go,Plus,Teams],['kimi-k3-1-pro']),
 ('OpenCode','availability','benign','2026-12-16',[Go,Plus,Teams],['muse-ember-1-1'])]
splitting -> ['limit','limit']
all five typed ok: 5 [True, True, True, True, True]   (directions all in DIRECTIONS)
```
Against the 14 `OpenCode` routes in `data/plan_cost_routes.json` (read-only):

| Record | Routes it hits unscoped (old form) | Routes it hits scoped |
|---|---|---|
| Argon | 14 | 1 (`opencode-go-gemini-4-argon-dollar-limit`) |
| Kimi | 14 | 1 (`opencode-go-kimi-k3-1-pro-dollar-limit`) |
| Ember | 14 | 0 (no Ember Go route exists yet; E378 adds them in 4.3) |

## Deviations and open questions
- **Argon scope:** the record is `plans:["OpenCode Go"]` only, as E375 prescribes. The Plus and Teams figures stay in the `change` text, marked as recorded for completeness.
- **Ember scope:** E375 only prescribes scoping for Argon and Kimi. I gave Ember a `modelIds` scope as the Verifier asked.
- **Stage 3 instants:** the Reddit and LINUX DO rows in `stage3/not-reached.tsv` borrow the stage-2 attempt instants, per the Verifier's alternative. The `search-cli` row uses the stage-3 run's `started_at`.
- **Unreachable venues (X, reddit.com direct):** they have no attempt instants, because they were never attempted. This is stated in the stage 1 notes.
- **Shared files:** none needed. 4.3 owns the `partitionSplits` and routes.

<!-- tool calls: {"bash": 30, "read": 1} -->
