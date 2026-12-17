# Muse Ember 1.1 on Muse Code Power: owner measurement (O234, 2026-12-17)

Owner decision O234 (Shafqat, 2026-12-17 01:47 UTC, verbatim): "Actually our measurement should be considered as good as 2 community reports and it should be reflected everywhere as applies."

The owner's own reading (archived note `2026-12-17-muse-power-value.md`, copied byte-identical from the executor input) measures the Muse Code Power ($50/month) weekly allowance at $126-139/month-equivalent API value from dashboard weekly-percent readings against API-priced call-log spend (8,933 Ember 1.1 calls, ~96% cache read). Monthly = weekly x 52/12 gives $546-602/month, i.e. a Value Multiple of 10.92-12.05x (midpoint 11.48x).

## How it is recorded

- Route `muse-code-power-muse-ember-1-1-owner-reading` in `data/plan_cost_routes.json` (model id `muse-ember-1-1`, plan Muse Code Power, fee $50, set-identified 10.92 / 11.48 / 12.05), graded `reports` under O234 (admitted concordant report pair standing, O74/O86), labelled "owner measurement counted as a concordant report pair (O234)". Plan cost divides by the 10.92x lower bound (E74).
- Allowance evidence: a Muse Code Power plan with the owner measurement in `data/plan_allowance_measurements.json` (single-seat class; O234 exception noted on the row).
- Meter denomination recorded for Muse Code Power as "not documented" (O126).
- Tier scaling (O232) deferred: no scaled Everyday/High/Maximum routes are recorded (Maximum would tie Power at this multiple); each other tier still needs its own measured reading.
- It moves no ValueRank ranking: Muse Ember 1.1 (`muse-ember-1-1`) is not a cohort configuration (cohort Muse Ember 1.0 keeps O233, unchanged and on hold). Dated 2026-12-17, after the 2026-12-03 release cutoff, it ages as fresh at the current cutoff and is flagged as dated after it wherever Bug Hunt Plan mode prices it.

Caveats carried on the route: observed usage, capacity not established; the ~96%-cached mix may not transport; the weekly meter carried Everyday usage over after the mid-week upgrade (inferred).
