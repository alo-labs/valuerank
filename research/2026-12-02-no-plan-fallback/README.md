# O224: no API-cost fallback on the Plan basis (2026-12-02)

The owner directed: "'API-cost Fallback' must not be used. Such models need to be excluded from ranking."

- A configuration with no eligible Plan route now has no Plan row, cost, rank or value. It is listed below the Plan ranking as not ranked on the Plan basis, and it stays ranked on the API basis.
- O222's duty carries over: every cell of such a configuration has a completed four-stage search (`research/2026-12-02-plan-allowances/`).
- `previous-anchors/` holds the a8 anchor objects that were current before this change. The re-freeze to a9 changes only the Plan rule text. O157 already kept fallback rows out of the Plan anchors and the clip gate, so the reference population and the anchor values are the same. The a8-to-a9 dual run is in `data/v3_dual_run*.json`.
- Released as v3.6.0 (draft r242).
