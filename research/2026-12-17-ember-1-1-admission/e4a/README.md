# E4a: AA capture applied, code prepared for the 38-row cohort

- `TDD-LOG.md`: red/green record. `post_apply_fixups.py`: run after `aa/apply_aa.py` (Gemini 4 Neon near family primary = `gemini-4-neon-medium`, E193/O51).
- Not committed here (not owned): `data/coverage_matrix.json` (build_aa_metrics side effect, E4 regenerates), `data/livebench.json`, `data/bug_hunt.json`, `data/tb4.json` (third-party lane), plan routes/measurements, `data/scores.json`.
- Known consequence: `tests/test_build_scores.py` world-fixture tests fail until the LiveBench/Bug Hunt/TB4 snapshots carry the 7 new ids (LiveBench "must contain exactly the current AA model cohort"); that is the third-party lane's data, not a code defect.
