**Advisor A-loop round 4, PLAN.md revision 27: 4 objections, none Critical or High, 1 Medium and 3 Low.** Nothing was edited or built; findings come from reading the plan, code, data and archives, plus short read-only simulations against today's registry.

## Accepted ta4 objections: all seven fixed

| ta4 # | Status in revision 27 |
|---|---|
| 1 | Fixed. E375 cites the archived API JSON with its sha256, corrects Kimi K3.1 Pro to $60 / 6.0 with a second typed record, adds the limit-equals-API test and gives the DeepSeek 1017 disposition. I re-read the archive: Argon go 15, Kimi go 60, Muse Ember 1.1 go 60. |
| 2 | Fixed. E378 defines three Muse Ember Go routes from a named template, with the region caveat and a route-selection test; WBS 4.3 writes them. |
| 3 | Fixed. WBS 4.1 extends the Anthropic search to Fable 5.2 and Haiku 5.5 on the Claude plans, with a field-for-field entry and a `cell_search_dates` test; the 5.6-only narrowing is not taken. |
| 4 | Fixed. The degraded-search deviation from O222 is in the WBS 6 decision list, and 4.1 requires real tools or logged limits for the pending searches. |
| 5 | Fixed. WBS 6 adds the dated clause to AGENTS.md:19, and the decision list says the v5 move has no target. |
| 6 | Fixed. The cutoff section names target day 2026-12-31, rehearsal the day before and go/no-go 2027-01-01 12:00Z. |
| 7 | Fixed. The 11 confirmed Go routes are re-captured, and the DeepSeek 1017 route is deliberately left and pinned "possibly-superseded". |

The 7.2c readiness note matches `third-party/vulcan/v5-status/README.md` (v5 page redirects to v4, no v5 data); v4 stays under O230.

## Objections

**1. WBS 4.3 and 7.2a: the build stops on any day from 2026-12-27 because the three report-pair routes carry no `admittedOn`. Severity: Medium.**
- **Problem:** `chatgpt-plus-gpt-6.2-sol-user-reports`, `chatgpt-plus-gpt-6.2-astra-user-reports` and `google-ai-pro-gemini-4-neon-user-reports` rest on reports dated 2026-11-25 to 11-30. These leave the 30-day window for the first time at this release. `admittedOn` appears nowhere in `data/plan_cost_routes.json` or PLAN.md, and I found no earlier triage of it.
- **Code evidence:**
  - `check_report_window` (plan_routes.py:326-331, called at value_v3.py:4593) raises E194 for a report outside the window without `admittedOn`.
  - `check_routes` (plan_admission.py:516-523) raises O81 when no cell passes, unless every report has `admittedOn`.
- **Simulation on today's registry:**

  | Build day | Without `admittedOn` | With `admittedOn: 2026-12-03` on the seven reports |
  |---|---|---|
  | 2026-12-17 | passes | passes |
  | 2026-12-27 | both checks fail (Neon first) | both pass |
  | 2026-12-31 | both checks fail; all three cells have 0 reports | both pass; multiples unchanged at 11.72, 8.19 and 27.93 |

- **Why it matters:** the 7.2a rehearsal would catch it, but only the day before the build. The fix is an evidence write in a file only 4.3 owns, on routes that price ranked rows (GPT-6.2 Sol ×5, Gemini 4 Neon ×3).
- **Second problem (crossing dates):** 7.2a and the cutoff section give soft-expiry crossings of 12-28, 12-30 and 12-31, taken from route-level dates. The build prefers the pair's `partitionStage` (plan_routes.py:711), which ages on the oldest report. With `admittedOn` set, Neon is already "possibly-superseded" on 12-27 and Sol and Astra both cross on 12-28; nothing changes between 12-28 and 01-02. So "an earlier build is preferred" holds only for 12-27.
- **Fix:**
  - Add to 4.3: stamp `admittedOn` (the v3.7.0 admission day, 2026-12-03, commit 1e2ad7f5) on each `independentReports` item of the three routes, under O127.
  - Red tests first: both checks fail at the planned cutoff day on today's registry and pass after the stamp, with the three multiples unchanged.
  - Record it in the decision list (alternative: the routes lose report grade and the rows fall back).
  - Correct the crossing dates in the cutoff section and 7.2a.

**2. WBS 3a contradicts 1.2b on `aa/build_cohort.py`. Severity: Low.**
- **Problem:** 3a says to build "this release's coverage file and cohort (… aa/build_cohort.py …) after WBS 2". 1.2b says `aa/cohort.json` must stay byte-identical because regenerating it refetches AA.
- **Evidence:** `research/2026-12-27-refresh/aa/build_cohort.py:41-52` fetches AA model pages over the network. `cohort.json` already exists with 41 configurations. t18 #6 fixed this for 1.2b only.
- **Fix:** 3a builds only the coverage file and points `COHORT` at the existing `aa/cohort.json`; `build_cohort.py` is not rerun. Add a hash check before the build.

**3. WBS 6 decision list: the VulcanBench "on request" route is not offered to the owner. Severity: Low.**
- **Problem:** AGENTS.md:19 says "v4 runs only on request". The headline effect of this release is that all nine Claude 5.6 rows and GPT-6.3 Astra low are unranked for lack of a v4 row, and the v5 move has no target. The list gives the owner no way to restore those rows.
- **Fix:** add one line as an alternative for the owner's return: ask VulcanBench for v4 runs of the missing configurations. This is not an action for this release (outreach is the owner's call) and changes nothing in O230.

**4. WBS 4.1: Haiku 5.5 queries sit on the long pole for a model outside the cohort. Severity: Low.**
- **Problem:** the new `aa/aa_mapping.json` has no Claude Haiku 5.5 family; the extended Anthropic search still runs Haiku 5.5 × three plans in all four stages. ta4 #3 required Fable 5.2 and made Haiku conditional.
- **Fix:** keep Fable 5.2 as mandatory. Either mark the Haiku queries as droppable first if the search threatens the 2026-12-31 target, with the reason logged, or record that they are kept deliberately because the Haiku routes are still published.

## Other checks that came out clean

- The three new typed records (Claude 2026-12-21 benign limit, Kimi, OpenCode Argon) pass `check_change_flags` and `check_change_records` on today's routes, and add no route failure beyond objection 1.
- The staged Claude 5.6 entry passes `check_o71_search`. Only Opus 5.6 and Sonnet 5.6 lack an O222-era staged entry in the current registry, and that entry covers them.
- I found no Orchestrator decision that needs an owner card: E367–E378 remain marked pending ratification and no O-numbered decision is changed. I found no wrong tier.

## Tally

Critical 0 · High 0 · Medium 1 (#1) · Low 3 (#2, #3, #4). Total 4.

<!-- tool calls: {"bash": 33} -->
