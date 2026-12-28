## New objections

1. **Location:** PLAN.md:349 (acceptance criteria), contradicting the changed E375 at PLAN.md:70. **Problem:** The unchanged acceptance line requires "every Go limit equals the archived API value", but rev25's E375 now excludes `opencode-go-deepseek-v4-1-flash-1017-dollar-limit` from the re-capture list and from the API-equality map by name, and the archive has no 1017 row (only `deepseek-v4.1-flash` = 1214, go 100). The acceptance criterion is therefore unsatisfiable as written for that route, or else verifiable only by the 1017→1214 mapping E375 now forbids. **Rule broken:** AGENTS.md O8 — "Nothing is transferred across efforts or versions". **Suggested fix:** Add the carve-out to line 349: "every Go limit equals the archived API value (the superseded DeepSeek 1017 route excepted, E375)". **Severity: Low** (both DeepSeek snapshots are outside the cohort, so no ranked value moves; but the final gate cannot verify acceptance as written).

## t21 verdicts (triage/t21.md)

- #1 fixed — PLAN.md:258-261 enumerates every E375/E378 write (Argon + Kimi updates, both OpenCode records, DeepSeek note, 11 re-captures, O235 cautions, three E378 routes) and assigns all E375/E378 tests to 4.3; E378 at PLAN.md:72 names `planPriceUsd: 10`, `apiEquivalentUsd: 60`, `plan: "OpenCode Go"` (verified: all 14 existing `opencode-go-*` routes carry `planPriceUsd: 10`; value_v3.py:1153 divides by it); the E378 route-selection test is added to 4.1 at PLAN.md:231.
- #2 fixed — DeepSeek is removed from the re-capture list and the route-to-API-id map (excluded by name, PLAN.md:70), kept at `capturedOn` 2026-11-11 with the superseded note; verified against the archive (`deepseek-v4.1-flash` is the 1214 snapshot, no 1017 row) and aa/unmapped-circles.md:25.
- #3 fixed — WBS 6 at PLAN.md:281 now reads "E367–E376 and E378", matching the header at PLAN.md:5.
- #4 fixed — PLAN.md:228 specifies amend-or-separate-entry logging with `searchedOn` on/after the 4.2 check, sequenced before 4.3 (PLAN.md:223), written by 4.3 with the `cell_search_dates` test for Fable 5.2/Haiku 5.5 × Pro/Max 5x/Max 20x (PLAN.md:262-263; verified cell_search_dates at value_v3.py:874-886 and the staged entry's current 5.6-only models in plan/anthropic-56/search-log-entry.json).

<!-- tool calls: {"bash": 26, "ctx_read": 4} -->
