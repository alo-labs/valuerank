# Adversarial review of the Rigorous report draft (2026-12-04)

Reviewer: Fable 5.2 subagent at medium effort (the reviewer the owner accepted for O209-style checks when the Perplexity session is unavailable). Read-only; checked every claim against the run folder.

Result: Critical 0, High 5, Medium 14, Low 11. All folded into `report.md` or answered there.

- H1 VulcanBench saturation omitted: added to the verdict and weaknesses.
- H2 judge panels differ by column: added as an owner flag and a weakness.
- H3 excluded high-coverage boards understated: full excluded table added (DuelLab GameBench 2 and GameFeel keep 16 ValueRank rows each); category scope made an owner flag.
- H4 "substantially" threshold not applied: stated (more than 2 rows lost in a ranking) and applied per ranking.
- H5 owner exclusions and must-rule failures missing: status column added (sudo L7 and CursorBench excluded by the owner, Code Migration O221, Vibe Code Bench O225, Arena and GBENCH relative rating, leaf duplicates).
- M1 to M14 and L1 to L11: coverage-cell agreement restated (one rater per cell, two verifiers); MacroscopeBench A2 partial stated; undated cohort rows named; MacroscopeBench licence reading softened (no grant, "proprietary"); no due diligence for MacroscopeBench stated; amendment timing stated; CWE-Bench-AA same-path rows stated; Amendment 4 screening shortfall stated; triage-grade caveats added as status notes; Kotlin, SlopCode and Vibe Code Bench relabelled Quick; discovery confidence lowered and unread leads listed; weak exclusions disclosed; SWE-Atlas-QnA-AA row count explained; access and fallback details added; refusal figures corrected by effort; angle count corrected to nine new; v5 trigger timing stated as uncertain; quote-check page merge disclosed; single-source caveat applied to both finalists.
