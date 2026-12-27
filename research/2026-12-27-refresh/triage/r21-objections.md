Round 21 review (rev 24 diff vs rev 23, scope as instructed). Verified against `opencode-go-v1-models.json` (`go.monthly_usage.go`: `gemini-4-argon` 15, `kimi-k3.1-pro` 60, `muse-ember-1.1` 60 + `limited_regions: true`, sha256 matches MANIFEST.tsv:12), `opencode-go-docs.md:187` region caveat, the 14 existing `opencode-go-*` routes in `data/plan_cost_routes.json`, `plan_routes.py`/`plan_admission.py`/`value_v3.py` lines cited, and the 2026-11-26 README (Kimi $15→$60 logged, never applied). Tiers in the changed parts are acceptable (4.1/4.3 remain high; the AGENTS.md:19 clause sits under WBS 6's existing high-tier leaf review).

## New objections

1. **Location:** PLAN.md:238–249 (WBS 4.3), PLAN.md:229–230 (WBS 4.1). **Problem:** The operative apply step still enumerates only "the E371/E372 routes" and "the Argon route update (E375)". It never commissions the Kimi K3.1 Pro route update, the second OpenCode typed record (4.3's "the Kimi and OpenCode Go limit records" is ambiguous), the DeepSeek notes line, the 12 re-captures, or the three E378 routes; 4.1's test list "(9 Claude 5.6 rows, Ember high/xhigh)" omits E378's Ember-max/Go selections; 4.3's red-test list omits the E375 API-equality/Argon/Kimi/re-capture tests. E378 also omits `planPriceUsd`, which the O198 recompute divides by (value_v3.py:1153). **Rule broken:** PLAN.md:343 acceptance — "every Go limit equals the archived API value"; runbook §1 hand-curated `plan_cost_routes.json` via WBS 4.3. **Fix:** Amend 4.3 to enumerate every E375/E378 write (Kimi update, second record, DeepSeek note, re-captures, E378 routes with full field list incl. `planPriceUsd: 10`) and assign the E375 tests to 4.3; add E378 selections to 4.1. **Severity: Medium.**

2. **Location:** PLAN.md:69 (E375, DeepSeek sentences and test map). **Problem:** The API lists only `deepseek-v4.1-flash` — named "DeepSeek V4.1 Flash 1214", canonical `deepseek/deepseek-v4.1-flash-1214`, go 100. There is no 1017 row, so "(…, DeepSeek)" is not a route "whose limit the archived API read confirms unchanged"; re-capturing the 1017 route fresh on 1214 evidence, and mapping `deepseek-v4-1-flash-1017 → deepseek-v4.1-flash` in the equality test, launders a snapshot transfer through provenance. **Rule broken:** AGENTS.md:19 (O8) — "Nothing is transferred across efforts or versions". **Fix:** Take E375's own alternative (retire/exclude the 1017 route as superseded), or keep it stale-dated with a superseded note and exclude DeepSeek from the re-capture list and the API-equality map. **Severity: Medium.**

3. **Location:** PLAN.md:275 (WBS 6). **Problem:** "E367–E376 (plus E377 only if 3e registers a banded record)" omits the new E378, contradicting the corrected header (PLAN.md:5) and the E378 row (PLAN.md:71); the ledger/emitter/AGENTS.md work for E378 is never commissioned. **Rule broken:** internal consistency with PLAN.md:5 — "this plan uses E367–E376 and E378". **Fix:** "E367–E376 and E378 (plus E377 only if 3e registers a banded record)". **Severity: Low.**

4. **Location:** PLAN.md:227–229 (WBS 4.1) and PLAN.md:240–242 (WBS 4.3); order at PLAN.md:223–224. **Problem:** The Fable 5.2/Haiku 5.5 extension says "the entry's `models` listing all four", but the existing Anthropic entry (searchedOn 2026-12-27, models = Opus/Sonnet 5.6 only) is neither amended (with the actual query day as `searchedOn`) nor supplemented by a new entry, and 4.3 still writes only "the targeted Claude 5.6 four-stage entry". The WBS 4 order names only "the Claude 5.6 part of 4.1" before 4.2, leaving the extension unsequenced. O71 coverage and cell search dates are keyed by entry `models`/`searchedOn` (value_v3.py `o71_coverage`/`cell_search_dates`), so the gap passes silently. **Rule broken:** AGENTS.md:36 (O167) — "needs a four-stage search for that provider"; O222/O71 entry dating. **Fix:** Specify a new (or amended, re-dated) Anthropic entry naming all four models, sequenced before 4.3, and have 4.3 write it. **Severity: Low.**

## ta4 verdicts

- #1 fixed (E375 decision text; see objection 1 on the WBS 4.3 enumeration)
- #2 fixed (E378 row + decision-list item; see objection 1)
- #3 fixed
- #4 fixed
- #5 fixed
- #6 fixed
- #7 fixed (E375 text; see objection 1)

<!-- tool calls: {"bash": 19, "ctx_read": 4} -->
