**A-loop round 10 advice on PLAN.md revision 45: 4 objections, one borderline Medium and three Low.**

All three accepted ta10 objections are fixed in the plan text. I checked them by diffing `triage/PLAN-rev42.md` against PLAN.md and reading the cited code and captures; I ran no builds or tests.

- **ta10 #1 (Low):** 3-0 now tests rate and ± half-width within 0.05 on the `(f"{model} ({effort})", agent)` key. 3c states the literal command and asserts the relative `capturePath`. The decision list carries the scrape-rebuild line.
- **ta10 #2 (Medium):** 3a sets each `sources[key].updated` and `updatedBasis` from this capture, under a red test with stated derivations and a ban list. Its four expected values match `aicd/capture.json` (December 26th, 2026), `argo/rows.json` (2026-12-22T12:02:23+00:00, chunk B622PqOf.js), `vulcan/capture.json` (2026-12-15) and the LiveBench release label. The tbench 4.0 read is dropped.
- **ta10 #3 (Low):** 1.4 names both tbench matcher tables, the three removals, the three additions and the `matchedN` record.

The 7.2c readiness note matches `third-party/vulcan/v5-status/` (307 to the v4 board, no v5 file at HEAD 9dcdd8e6). VulcanBench v4 stays under O230 and no owner decision is changed. I found no wrong tier and no decision that needs an owner card.

---

**1. E376, WBS 1.5 and 3a (PLAN.md E376 row; 1.5; 3a "per E376 and only if the 1.5 evidence check confirms it"): the captures point to the "different project" branch, and that branch is not specified. Severity: Medium (borderline Low).**

- **Problem:** the plan treats "Bug Fixing Test is the renamed Bug Finding project" as the expected outcome. For the other outcome it says only "nothing is applied" and, in 3a, "the metric text and that ban stay as they are".
- **New evidence:** I diffed `rawCells` in `aicd/leaderboard-allrows-parsed.json` between the 2026-12-17 and 2026-12-26 captures, over the 73 (model, harness) keys present in both.
  - The five O236 columns (Laravel, React-TS, Python, Improve-Speed, Edge-case) are identical in 73 of 73 rows once the reorder is undone.
  - The sixth column differs in 73 of 73 rows. For example, GPT-6.3 Astra (High) goes from 16.08 to 19.75.
  - The header changed from "Bug Finding Test (max 20)" to "Bug Fixing Test (max 20)".
  - So every total changed through that column and the penalty alone. A plain rename would not re-score every model, which makes a replaced or reworked test the likelier reading.
- **Why it matters:**
  - Under "nothing is applied", 1.5's parser has no rule for the header "Bug Fixing Test", and its own red test fails on an unknown header.
  - 3a would keep the copied metric text (`e4b/build_third_party.py:234-235`): "the Bug Finding column and the consistency penalty are excluded (bug finding overlaps Bug Hunt, O215)". That would publish a column name the board no longer has, with a reason written for a different test.
  - No ranked value moves in either branch, and O236's 80-point composition is unchanged. The harm is a wrong published sentence and a possible stall, which is why this is borderline.
- **Fix:**
  - State in 1.5 that in both branches the parser binds the five O236 columns by header and records any other project column, with its header text, as excluded.
  - Give 3a a metric text that is true in both branches, for example: "the board's sixth project column (headed 'Bug Fixing Test' at this capture, 'Bug Finding Test' on 2026-12-17) and the consistency penalty are excluded (O236)". Keep the O215 overlap reason only if identity is confirmed.
  - Put the 73-of-73 result in E376 and in the decision-list item. The owner question becomes whether a reworked sixth project should stay excluded.
  - Use the 73-of-73 identity of the five in-scope cells as 1.5's value-level test.

**2. WBS 3a and the `data/leaf_evidence.json` row; E370 "O38 searches logged": the copied coverage builder cannot produce the searches the five stub rows need. Severity: Low.**

- **Problem:** `check_leaf_searches` (value_v3.py:306-319) requires a logged search within 7 days for every missing leaf of every incomplete configuration. The five E370 stubs lack every AA leaf except the FrontierCode supplement, so about 7 AA leaves each need a search.
- **Evidence:**
  - The 2026-12-17 `coverage/build_coverage.py` generates searches only for board leaves. `LEAF_BOARD` (:582-583), `BOARD_SOURCE` (:664) and `LEAF_LABEL` (:679) have no AA-leaf key, so `build_leaf_searches` (:705-706) raises `KeyError` on one.
  - `data/leaf_evidence.json` holds no AA-leaf search dated 2026-12-17.
  - The same builder still reads `frontierCode20`, `automationBenchPartialScore` and `critptAgenticHard` (:554-556) and lists `critpt` in `TRACKS` (:577-581). Plan 1.2 and 1.2b name other readers but not this file.
  - No earlier triage file raises this.
- **Why Low:** every path fails loudly, in the copied builder or at the build gate. The cost is late discovery, possibly at the 7.2a rehearsal the day before the build.
- **Fix:** in 3a, name the copied builder's `FRACTION_FIELDS`, `AA_LEAF_KEYS` and `TRACKS`: new field names, `frontierPhysics` in place of `critpt`. Add an AA-leaf search path for the five stubs, with a record of the stub-page re-read and its date (E282 precedent). Add a pre-7.2a check that every `(id, missing leaf)` pair has a search dated within 7 days of the planned cutoff.

**3. WBS 3a, the `data/bug_hunt.json` row: the copied builder writes "read 2026-12-17" into new rows' notes. Severity: Low.**

- **Problem:** `e4b/build_third_party.py:108-110` builds each fresh record's `note` as "…read 2026-12-17 at {BUG_COMMIT[:7]}…" and " Read 2026-12-17 at 436b2f3." With `BUG_COMMIT` moved to f74fd0b, the 24 board rows dated 2026-12-20 to 12-25 (Opus 5.6, Sonnet 5.6 and others) would get "read 2026-12-17 at f74fd0b".
- **Evidence:** these notes are published. 24 files under `site/data` carry the current string. 3a's test bans "2026-12-17 read instants", which reads as the `*_READ_AT` constants, and its `updatedBasis` ban list covers only `sources`.
- **Fix:** derive the note's date from `bug["readAt"][:10]` and the commit from `BUG_COMMIT`. Add a test that no fresh `models[].note` contains "2026-12-17" and that carried records keep their old note unchanged.

**4. WBS 4.1 and 4.3 (E375 OpenCode Go scope; E378): the Hy4 flash row on OpenCode Go has no recorded disposition. Severity: Low.**

- **Problem:** O198 gives every cohort model the Go page lists a dollar-limit route. Tencent Hy4 Flash is in the cohort (retained, `aa/cohort.json`). `plan/freshness/README.md:38-44` calls the new Go rows "all non-cohort except Ember 1.1".
- **Evidence:** the archived API (`plan/freshness/archive/opencode-go-v1-models.json`) lists id `hy4-flash`, name "Hy4.1 flash", canonical `tencent/hy4-flash`, release 2026-11-30, go 100, prices $0.07 / $0.281 / $0.003 cache read. AA's Tencent Hy4 Flash page has the same three prices, with release date 2026-11-16. The registry has no Hy4 route.
- **Why Low:** Hy4 Flash is listed, not ranked, so no ranked value moves. Either answer is defensible. The gap is that the plan records neither.
- **Fix:** add one line to the OpenCode Go staged search and the decision list. Recommendation: no route, because the name and release date indicate a different version (O8), with the identical prices noted. Alternative: an E378-style route at 10.0.

---

**Tally:** Critical 0 · High 0 · Medium 1 (#1, borderline Low) · Low 3 (#2, #3, #4). If the Triager rates #1 Low, this round is clean and counts as the first of the two needed.

<!-- tool calls: {"bash": 46} -->
