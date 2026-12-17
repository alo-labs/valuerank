# Bug Hunt: Plan / API cost axis (draft plan, 2026-12-17)

Owner ask (2026-12-17 01:24 UTC): make the Bug Hunt chart's cost axis selectable, Plan or API. In Plan mode only rows
with a known plan allowance show. Ember 1.1's allowance now has a data point from the owner's own usage
(Mac: ~/projects/agents-env/omni/research/2026-12-17-muse-power-value.md): Muse Code Power $50, about $575/month
API-equivalent, Value Multiple ~11.5x (11.0-12.1x). Owner decision on the card (01:28 UTC): Plan mode prices every row whose
model has a plan route, whatever harness ran it ("Any harness").

## Smallest user-visible result
On /rankings/bug-hunt/ and the home page Bug Hunt tab: a Plan / API toggle. API (current behaviour, default) is unchanged.
Plan shows only rows whose model has a plan route; x = plan cost per run = board cost per run / the model's Value
Multiple; its own cost frontier; table cost column shows plan cost with the plan named. Ember 1.1 is plan-priced
from the owner's reading. Verify: unit tests on the builder, e2e on the toggle, screenshots of both modes, live check.

## Design
1. Builder (`valuerank/build_bug_hunt_board.py`): map each board row's model to a ValueRank model slug (name + effort,
   reusing the leaf's matching in data/bug_hunt.json where it exists, else a name map); take the model's
   selected Plan route with the methodology's own selector (`plan_routes.route_selection` / `plan_cost`), effort-invariant
   per O87/O88 (a route for the same model at another effort serves, flagged as such). Each row gains
   `plan: {costUsd, valueMultiple, routeId, planLabel, grade, flags}` or `null`; the document gains `planFrontier` ids
   and counts. Rank (by bugs) is unchanged in both modes.
2. Ember 1.1 route: a new route record for Muse Ember 1.1 on Muse Code Power from the owner's reading, graded as an
   owner measurement (one observer, own account), and scaled to Everyday/High/Maximum at Meta's ratios (O232),
   each scaled figure labelled. Needs a new owner decision record (O234) in AGENTS.md and the ledger, because O233
   held Ember without a Plan route until a fresh Muse Code reading existed: this is that reading, for Ember 1.1.
   Source capture archived under research/2026-12-17-muse-ember-1-1-plan-reading/.
3. Site: a basis toggle on the Bug Hunt chart (and the home tab, where the basis toggle is hidden today). Plan mode:
   filter chart and table to plan-priced rows, plot plan cost, draw the Plan frontier (same chart rules: dotted light
   gray point to point, provider colours, no outlines), summary text names the plan basis and how many rows are
   priced. URL state keeps the basis. Default stays API.
4. Tests first (TDD): builder test that a known row gets the expected plan cost and that unmatched rows get null;
   Ember 1.1 row priced at cost / 11.5; e2e test that the toggle switches the axis title, row count and frontier.

## Out of scope (logged separately)
Admitting Muse Ember 1.1 into the ValueRank rankings: a cohort change that needs every leaf for its exact
configuration (AA Index rows, FrontierCode, Terminal-Bench, VulcanBench...), new anchors and a methodology release.
Scope it in its own thread.
