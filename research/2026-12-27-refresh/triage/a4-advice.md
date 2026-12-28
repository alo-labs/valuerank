**Advisor A-loop round 3, PLAN.md revision 23: 7 objections, none Critical or High, 3 Medium and 4 Low.** Nothing was edited or built; findings come from reading the plan, code, data and archived captures, plus short read-only checks.

## Accepted ta3 objections: all fixed

| ta3 # | Status in revision 23 |
|---|---|
| 1 | Fixed: WBS 3e (high, before 7.2a) owns the prices capture and the E170 gate with a red-first check script, a slip action and an acceptance line. |
| 2 | Fixed: the forecast is in Risks and first in the WBS 6 decision list, labelled "ValueRank ranking"; 7.2a figures replace it and go to the coordinator. |
| 3 | Fixed: 2.3 stays medium with a second reader, and its rationale was corrected in rev 22. |
| 4 | Fixed: the rehearsal is valid only for its pinned day; crossing dates are 12-28, 12-30 and 12-31; the flagged-row count is compared. |
| 5 | Fixed: 1.2b regenerates the missing-leaves output, keeps `cohort.json` byte-identical and has the pre-write guard. |
| 6 | Fixed: O235 donors stay in `routes`, with a donor-resolution test. |
| 7 | Fixed: the E373 entry states the two-decision dependency for the Claude 5.6 rows. |
| 8 | Fixed: the Plan-side acceptance line is present. |
| Relay 02:30Z | Fixed: 7.2c is a readiness note, the what-if branch is deleted, and v4 ships under O230. |

## Objections

**1. E375 and WBS 4.3 (OpenCode Go Argon route): the cited source file does not contain the limit, and the same stale-limit error is left on another published route. Severity: Medium.**
- **Problem (provenance):** E375 points the route's `sourceReference`/`sourceUrl` at `plan/freshness/archive/opencode-go-docs.html` (MANIFEST.tsv:10). That page has carried no per-model limits since 2026-11-26. The $15 figure is only in `archive/opencode-go-v1-models.json` (`go.monthly_usage.go: 15`; sha256 `9dc48a5e…`).
- **Evidence:** the archived HTML has no Argon dollar figure and no `monthly_usage`. `research/2026-11-26-plan-allowances/opencode-go/README.md` Finding 1 says the limits moved to the model-list API.
- **Problem (stale sibling):** `opencode-go-kimi-k3-1-pro-dollar-limit` stores `monthlyLimitUsd: 15` and multiple 1.5. The API has shown $60 since 2026-11-26 and still does. The route is published today ("OpenCode Go $10 · Kimi K3.1 Pro · published dollar limit ($15 a month)" in `site/plans/index.html` and `raw-data.md`).
- **Why it matters:** E375's own reason for fixing Argon is that O198 recomputes from the stored limit, "so a stale $30 would publish silently" (value_v3.py:1153). That applies equally to Kimi K3.1 Pro, which is also non-cohort. The plan's test "no other OpenCode Go route is flagged" would lock the stale figure in.
- **Related:** `opencode-go-deepseek-v4-1-flash-1017-dollar-limit` names a snapshot OpenCode now lists as "1214".
- **Fix:**
  - Cite the API JSON, with its hash, as the limit source; keep the docs page only for fee and terms.
  - Add a 4.3 test that every `provider_dollar_limit` route's `monthlyLimitUsd` equals the archived API value for its model.
  - Update Kimi K3.1 Pro to $60 / 6.0 with a typed benign record, or move it to `excludedRoutes` with a reason.
  - Record a disposition for the DeepSeek 1017 route.

**2. WBS 4 / E375: Muse Ember 1.1 on OpenCode Go ($60 limit) is neither routed nor decided. Severity: Medium.**
- **Problem:** the freshness check found Muse Ember 1.1 added to Go at $60 a month and said "Whether the Ember 1.1 Go row should be routed/flagged is the owner's classification, not decided here" (`plan/freshness/freshness.json`, OpenCode finding). The plan never mentions it.
- **Rule:** O198 says "Each cohort model the page lists … therefore takes limit / fee as its Value Multiple". Ember 1.1 max, high and xhigh are cohort rows.
- **Effect:** probably no rank change, since Muse Code Power at 10.92 beats 6.0 under O219; this is my reading, not a build. But the Go route would appear as a disclosed alternative, and for high/xhigh it would be a non-transfer route beside the E372 assumption. The API marks the model `limited_regions: true`.
- **Fix:** decide it explicitly as an E-decision in the WBS 6 list. Either add three Go routes on the existing GPT-6 Luna pattern with the region caveat, or record why O198's list is read as fixed at the 2026-11-11 page. Either is defensible; silence is not.

**3. WBS 4.1 / E375: the Anthropic four-stage search owed under O167 covers only the 5.6 cells. Severity: Medium.**
- **Problem:** the freshness check found an Anthropic limit change (holiday promotion, 2026-12-21) on all Claude plans. The staged entry that satisfies `check_freshness` lists `models: ["Claude Opus 5.6", "Claude Sonnet 5.6"]`, and its stage queries are all 5.6 strings (`plan/anthropic-56/stage1/queries.md`).
- **Rule:** O167 says a found change "needs a four-stage search for that provider"; O164 says a registered limit change "opens the affected cells sooner". The code checks only the provider string (value_v3.py:843-848), so the gate passes regardless.
- **Why it matters:** Claude Fable 5.2 (three ranked rows, on Max 5x and Max 20x Wokey-transfer routes) was last searched on 2026-12-17, before the change. I found no earlier triage of this point.
- **Fix:** extend the Anthropic search to Fable 5.2 × its plans (incremental queries in each stage, `models` updated). Otherwise state in E375 and the decision list why a 5.6-scoped search discharges O167 for Anthropic.

**4. WBS 4.1 and the WBS 6 decision list: the Claude 5.6 search ran degraded, and the plan does not disclose it. Severity: Low.**
- **Evidence:** `plan/anthropic-56/search-log-entry.json` records no web-search tool (direct fetches instead), Reddit unreachable in all four stages, X unavailable, and stages 2–4 "by hand". O222 specifies HyperResearch "run headless through its `/hyperresearch` pipeline".
- **Why it matters:** the outcome likely stands, because every 5.6 reading falls inside the promotion window. But E371's 27 assumption routes rest on "0 reports found".
- **Fix:** add one decision-list line stating the limitations. Require the pending Kimi and OpenCode searches to use real search tools, or to log the same limits.

**5. WBS 6: the VulcanBench v5 sentence in AGENTS.md and quality.py will be false at release. Severity: Low.**
- **Evidence:** AGENTS.md:19 says "v5 is draft data at top effort only", and valuerank/quality.py:66 refers to the v5 launch. `third-party/vulcan/v5-status/README.md` shows the v5 page now redirects to v4 and the repository has no v5 data.
- **Fix:** add a dated factual clause ("as of 2026-12-27 the v5 page is withdrawn") without touching O230. In the decision list, say the planned v5 move currently has no target, not just "stays on v4".

**6. Cutoff section and 7.2a: no target build day. Severity: Low.**
- **Problem:** the only date is the hard bound, 2027-01-02T22:54Z. Each day of slip past 12-27 adds lifecycle flags (12-28, 12-30, 12-31 on today's registry). Missing the bound forces a full AA re-capture and possibly a new cohort.
- **Fix:** name a target day and a latest go/no-go day at least one day before the bound, with the rehearsal the day before the target. State that an earlier build is preferred.

**7. E375: only the Argon route gets `capturedOn` 2026-12-26. Severity: Low.**
- **Problem:** the three cohort GPT-6 Luna Go routes (low, medium, high) keep `capturedOn` 2026-11-11. That is 46 days old at the cutoff, so they are "possibly-superseded" (plan_routes.py:199, :230). Yet the same 2026-12-26 API read confirmed their $15 limit.
- **Caveat:** earlier releases also left these dates alone, and I did not check whether any Luna row selects its Go route.
- **Fix:** either re-capture every dollar-limit route whose limit the archived read confirms, or state that only changed routes are re-captured, so the mixed labels are deliberate.

## Checked, no objection
- **Tiers:** all acceptable, including 7.2c at medium and 1.2b at low.
- **Owner decisions:** no O-numbered decision is changed without a flag.
- **AI Coding Daily:** the capture's columns sum to the board total (80 points plus the Bug column), consistent with O236 and E376.
- **Muse Ember 1.1 high/xhigh:** both have VulcanBench v4 rows (n=23), so they can rank where the plan expects.
- **Order:** red/green, re-freeze, pinned regeneration and the slip steps are coherent.

## Tally

| Severity | Count | Items |
|---|---|---|
| Critical | 0 | none |
| High | 0 | none |
| Medium | 3 | 1, 2, 3 |
| Low | 4 | 4–7 |

No rejected objection is re-raised. Item 3 is adjacent to ta2 #6 (rejected) but concerns Anthropic's search scope, not whether Kimi or OpenCode need a search.

<!-- tool calls: {"bash": 47} -->
