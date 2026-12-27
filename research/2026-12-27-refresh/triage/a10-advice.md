**A-loop round 9 advice on PLAN.md revision 42 (Advisor, read-only)**

The accepted ta9 objection is fixed, and I found three Lows on the whole plan and nothing above Low. By my rating this round is clean, the second of the two consecutive clean rounds needed.

**ta9 fix check**

| ta9 # | Fixed? | Where |
|---|---|---|
| 1 (Low): tbench.ai 4.1 scrape file never saved | Yes, with two residuals (objection 1) | Substep 3-0 (PLAN.md:212-222) rebuilds `tbench/tbench-scrape-2026-12-26.json` from `rendered-v41-rows.txt` with a red test and a byte-identity check. The file is named in the WBS 3 row (:204), 3a (:228-229) and 3c (:233), the pin is literal, and the §1 refresh:external cell (:118) is corrected. |

I checked the fix against the files:
- **Source rows:** `rendered-v41-rows.txt` has 63 rows, sha256 dc381b59…, matching `tbench/capture.json`. All 63 split into 7 cells and pass `parse_rate` and `parse_cost`.
- **Pin:** `VALUERANK_NOW=2026-12-26T23:20:35.777Z` parses, and `iso_z()` stamps `2026-12-26T23:20:35Z` (clock.py drops the milliseconds).
- **Diff since my last round:** the rev 41 to rev 42 diff contains only 3-0 and its references.
- **VulcanBench:** the 7.2c readiness note still matches `third-party/vulcan/v5-status/README.md` (307 to the v4 board, HEAD 9dcdd8e6, no v5 data). v4 stays under O230 and no what-if is run.

**Objections**

**1. WBS 3-0 (PLAN.md:218-222) and 3c (:232-233): the rate test is ambiguous enough to trigger the re-scrape fallback wrongly, and the 3c command is not stated. Severity: Low.**

- **Problem (a), the rate comparison:** 3-0 says "every rate equals rows-v41.json's for the same model and agent to one decimal". Two rows fail a naive `round(x, 1)` or `f"{x:.1f}"` comparison:
  - Qwen4 Max (xhigh): payload 45.15, rendered 45.2%, Python rounds to 45.1.
  - Fable 5 (max): payload 44.85, rendered 44.8%, Python rounds to 44.9.
  - With a tolerance of |rendered − payload| ≤ 0.05 plus a small epsilon, all 63 rows match, and so do all 63 ± half-widths. I simulated both forms.
  - The plan makes a re-scrape "the fallback only if the conversion test cannot pass", so a naive test could cause an unnecessary re-scrape that moves the tbench capture off 2026-12-26.
- **Problem (b), the join key:** the payload has 76 rows with `model` and `effort` in separate fields. The key must be (`"{model} ({effort})"`, agent); that key is unique in the payload and all 63 rendered rows hit it.
- **Problem (c), the 3c command:** 3c says "run valuerank.build_tb4" with no arguments. `build_tb4.py:61` then defaults to the absolute `DATA / "tb4-scrape.json"`, and :122 writes `capturePath: str(input_path)`. That would publish `/Users/shafqat/…` in `data/tb4.json` and `site/data/benchmarks/terminal-bench-4.json`. The current published value is the relative `data/tb4-scrape.json`, as `package.json:14` produces. The byte-identical second run would not catch this.
- **Problem (d), the decision list:** ta9 said to record the rebuild choice in the WBS 6 decision list. The list at PLAN.md:386-395 does not mention it.
- **Fix:**
  - State the test as |rendered − payload| ≤ 0.05 (plus epsilon) on the key above, for both the rate and the ± half-width.
  - Write the 3c command literally: `python3 -m valuerank.build_tb4 data/tb4-scrape.json data/tb4.json` from the repository root, and assert `source.capturePath == "data/tb4-scrape.json"`.
  - Add one decision-list line: scrape rebuilt from the saved rendered rows; alternative, re-scrape.

**2. WBS 3a (PLAN.md:223-229) and the swe_tracks row (:202): the copied builders carry hard-coded source-update literals that 3a's test does not catch. Severity: Low.**

- **Problem:** 3a's test asserts only that the copied `build_third_party.py` names "no 2026-12-17 path, no 2026-12-17 read instant and not the Dec-17 commit". The source's own update dates are literals with other dates, so they pass that test unchanged:
  - `e4b/build_third_party.py:230-231`: AI Coding Daily `"updated": "2026-12-06"` with an `updatedBasis` describing the 2026-12-06 rerun. The board is now dated 2026-12-26, re-scored, with columns reordered (`aicd/capture.json` `boardUpdated`).
  - `:235`: the AI Coding Daily metric text says "the Bug Finding column". Under E376 the column is now "Bug Fixing Test".
  - `:248-249`: Argo `"updated": "2026-12-14"`, chunk `ClNXxhj3.js`. The plan's own facts say Argo is 2026-12-22.
  - `:241-243`: VulcanBench `updatedBasis` says "the board was archived on 2026-12-05", which is the present-tense wording WBS 6 otherwise dates.
  - `:218-219`: LiveBench `updatedBasis` ends "as re-read 2026-12-17".
  - `coverage/build_coverage.py:135, :164, :195, :259-275, :400, :505, :636-637` hold the same kind of literals and `< "2026-12-17"` asserts.
- **Why it matters:** these values are published. `sources[key].updated` is the O60 `sourceUpdated` (value_v3.py:750), the `source.<leaf>.updated` draft figure (draft_figures.py:230) and the fallback `publishedOn` (value_v3.py:265). A stale AI Coding Daily date would ship silently. The build runs after the capture, so `check_source_clocks` (value_v3.py:977-979) never tests it.
- **Second gap in 3a:** `build_coverage.py:500` also reads `tbench-v40-scrape-2026-12-17.json`. This capture has no 4.0 file, because the 4.0 URL serves the 4.1 board (`tbench/capture.json` note). The copied builder fails there, loudly, and the plan names only the 4.1 path.
- **New:** no r*, t* or ta* file mentions `updatedBasis` or these literals. r4 #7 and t4 #7 fixed only the field names.
- **Fix:**
  - In 3a, set each `sources[key].updated` and `updatedBasis` from this capture's files (AI Coding Daily 2026-12-26, Argo 2026-12-22, VulcanBench 2026-12-15 with the dated wording, LiveBench 20261106 with its re-read instant).
  - Add a test that each `updated` equals the value in the matching `third-party/*/capture.json` or `rows.json`, and that neither copied builder contains any `2026-12-0`/`2026-12-1` date literal outside a named allow-list (2026-12-05 archive date, 2026-12-15 VulcanBench update, 2026-12-03 O227 note).
  - Reword the "Bug Finding column" text per E376.
  - Drop the 4.0 read from the copied `build_coverage.py`, with `versionsOffered` saying the 4.0 URL serves the 4.1 board.

**3. WBS 1.4 (PLAN.md:154-156): the tbench alias work should name removals and the two matcher tables. Severity: Low.**

- **Problem:** 1.4 lists onboarding only as additions ("tbench alias lists").
  - `tests/test_build_tb4.py:64` requires every `EXACT_ALIAS` value to be in `data/aa_metrics.json`. Three aliases point at ids no longer in aa/cohort.json: `gemini-4-carbon`, `muse-ember-xhigh`, `claude-opus-5-5` (build_tb4.py:30-33).
  - The 63 rendered rows carry three new exact cohort rows: "Opus 5.6 (max)", "Sonnet 5.6 (max)" and "Muse Ember 1.1 (xhigh)". The last is now the cohort id `muse-ember-1-1-xhigh`, while the comment at build_tb4.py:35 says it gets no alias.
  - `exact_match.TB4_BASE_NAMES` (:64) lists "Muse Ember 1.1" as `("muse-ember-1-1",)` only and has no Opus 5.6 or Sonnet 5.6 entry.
- **Why Low:** the stale aliases fail loudly in verify. Terminal-Bench is AA's own leaf, so tbench.ai only gap-fills (value_v3.py:236). A missing new alias only understates `matchedN` in the generated "official rows" sentence (emit_docs.py:2114) and the site's benchmark page.
- **Fix:** in 1.4, name both tables (`build_tb4.EXACT_ALIAS`, `exact_match.TB4_BASE_NAMES`): remove the three departed aliases, add the three new exact rows, and record the expected `matchedN` once 3c has run.

**Checked with no objection**

- **Owner decisions:** nothing since revision 41 changes an O-numbered decision. 3-0 is a reversible build-input step with no cost or scope change, so no card is needed.
- **Clocks:** the tbench capture stays on 2026-12-26, inside O59. O60 is not engaged because the capture precedes the cutoff; the board's last update (2026-12-22) precedes the cutoff day in any case.
- **Order and tiers:** 3-0 sits before 3a and 3c, and 3c still follows WBS 2 (it reads `aa_metrics.json`). No tier looks wrong.
- **Execution order:** red-first tests, the a15 guard, the rehearsal's per-day validity, the recovery flags and the pinned regen are unchanged from round 8 and remain coherent.

**Tally:** Critical 0 · High 0 · Medium 0 · Low 3 (total 3).

<!-- tool calls: {"bash": 30} -->
